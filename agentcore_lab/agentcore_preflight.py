#!/usr/bin/env python3
"""
Bedrock AgentCore preflight / health check  —  SINGLE FILE, run it as-is.

PURPOSE (for the DevOps / account owner)
----------------------------------------
Run this yourself with YOUR credentials to confirm every AgentCore capability works
in this account BEFORE handing credentials over. Each check prints one of:

    PASS    – the call succeeded (capability + IAM both good)
    DENIED  – AccessDenied: IAM is missing the permission (THIS is what to fix)
    ERROR   – something else (service not enabled, wrong region, old boto3, throttling)
    SKIP    – prerequisite for this check didn't pass

It exercises the two things that actually prove an agent can run end-to-end —
a real Bedrock model call and a real sandbox code execution — and verifies IAM
reachability for every other AgentCore service. It creates NO lasting resources
(the one session it opens is closed in a finally block).

HOW TO PROVIDE CREDENTIALS  (pick ONE — nothing is hardcoded)
-------------------------------------------------------------
A) Paste the STS JSON blob into an env var (same shape AWS CLI / assume-role emits):

     export AGENTCORE_AWS_CREDENTIALS='{
       "Credentials": {
         "AccessKeyId": "ASIA...",
         "SecretAccessKey": "...",
         "SessionToken": "...",
         "Expiration": "..."
       }
     }'

B) Or use the standard AWS chain (env vars / named profile / instance role):

     export AWS_ACCESS_KEY_ID=...  AWS_SECRET_ACCESS_KEY=...  AWS_SESSION_TOKEN=...
     #   ...or...
     export AWS_PROFILE=your-profile

OPTIONAL TUNING
---------------
     export AGENTCORE_REGION=ap-south-1                                  # default below
     export AGENTCORE_MODEL_ID=global.anthropic.claude-haiku-4-5-20251001-v1:0

REQUIREMENTS
------------
     pip install -U boto3        # needs a recent boto3 that knows the AgentCore services

Exit code: 0 if no check is DENIED, else 1 (so it can gate a pipeline).
"""

import json
import os
import sys

try:
    import boto3
    from botocore.exceptions import ClientError, BotoCoreError, UnknownServiceError
except ImportError:
    sys.exit("boto3 is not installed. Run:  pip install -U boto3")

REGION = os.environ.get("AGENTCORE_REGION", "ap-south-1")
MODEL_ID = os.environ.get("AGENTCORE_MODEL_ID", "global.anthropic.claude-haiku-4-5-20251001-v1:0")

# Built-in AgentCore tool identifiers (always present once the service is enabled).
CODE_INTERPRETER_ID = "aws.codeinterpreter.v1"

PASS, DENIED, ERROR, SKIP = "PASS", "DENIED", "ERROR", "SKIP"
ICON = {PASS: "✅", DENIED: "🔒", ERROR: "⚠️ ", SKIP: "➖"}

results = []  # (name, status, detail)


def record(name, status, detail=""):
    results.append((name, status, detail))
    print(f"  {ICON[status]} {status:<6} {name}" + (f"  — {detail}" if detail else ""))


def classify(exc):
    """Map an AWS exception to (status, short detail). AccessDenied -> DENIED."""
    if isinstance(exc, ClientError):
        code = exc.response.get("Error", {}).get("Code", "")
        msg = exc.response.get("Error", {}).get("Message", str(exc))
        if code in ("AccessDeniedException", "AccessDenied", "UnauthorizedException"):
            return DENIED, f"{code}"
        # A ValidationException means IAM ALLOWED the call (it reached the service) but
        # our throwaway params were off — still proves the permission exists.
        if code in ("ValidationException", "ResourceNotFoundException"):
            return PASS, f"reachable (got {code}, IAM ok)"
        return ERROR, f"{code}: {msg[:120]}"
    if isinstance(exc, UnknownServiceError):
        return ERROR, "boto3 too old for this service — pip install -U boto3"
    if isinstance(exc, (BotoCoreError, AttributeError)):
        return ERROR, str(exc)[:140]
    return ERROR, f"{type(exc).__name__}: {str(exc)[:120]}"


def load_dotenv():
    """Populate os.environ from a .env file (cwd, this dir, or parent) without
    overriding real env vars. Handles multi-line single/double-quoted values."""
    here = os.path.dirname(os.path.abspath(__file__))
    for path in (os.path.join(os.getcwd(), ".env"),
                 os.path.join(here, ".env"),
                 os.path.join(here, "..", ".env")):
        if not os.path.isfile(path):
            continue
        with open(path) as f:
            lines = f.read().splitlines()
        idx = 0
        while idx < len(lines):
            line = lines[idx]; idx += 1
            s = line.strip()
            if not s or s.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            key = key.strip()
            if key.startswith("export "):
                key = key[len("export "):].strip()
            val = val.lstrip()
            if val[:1] in ("'", '"'):
                q = val[0]
                body = val[1:]
                if body.rstrip().endswith(q):
                    val = body.rstrip()[:-1]
                else:  # value spans multiple lines until the closing quote
                    parts = [body]
                    while idx < len(lines):
                        nxt = lines[idx]; idx += 1
                        if nxt.rstrip().endswith(q):
                            parts.append(nxt.rstrip()[:-1]); break
                        parts.append(nxt)
                    val = "\n".join(parts)
            else:
                val = val.strip()
            os.environ.setdefault(key, val)
        return  # first .env found wins


def build_session():
    load_dotenv()
    # Accept the documented var plus common variants (incl. the .env's misspelling).
    raw = (os.environ.get("AGENTCORE_AWS_CREDENTIALS")
           or os.environ.get("AWS_CREDENTIALS")
           or os.environ.get("AWS_CREDENTAILS"))
    if raw:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            sys.exit(f"AGENTCORE_AWS_CREDENTIALS is not valid JSON: {e}")
        c = data.get("Credentials", data)  # accept the full blob or just the inner object
        return boto3.Session(
            aws_access_key_id=c["AccessKeyId"],
            aws_secret_access_key=c["SecretAccessKey"],
            aws_session_token=c.get("SessionToken"),  # absent for long-term keys
            region_name=REGION,
        )
    # Fall back to the default credential chain (env vars / profile / role).
    sess = boto3.Session(region_name=REGION)
    if sess.get_credentials() is None:
        sys.exit(
            "No credentials found.\n"
            "Set AGENTCORE_AWS_CREDENTIALS (JSON blob) or the standard AWS_* env vars / AWS_PROFILE.\n"
            "See the header of this file for examples."
        )
    return sess


def safe(name, fn):
    """Run fn(); record PASS, or classify the exception. Returns True on PASS."""
    try:
        fn()
        record(name, PASS)
        return True
    except Exception as e:  # noqa: BLE001 - we classify everything for the report
        status, detail = classify(e)
        record(name, status, detail)
        return False


# ----------------------------------------------------------------------------- checks
def main():
    sess = build_session()
    print(f"\nBedrock AgentCore preflight — region={REGION}  model={MODEL_ID}\n")

    # 1. Identity — confirms the creds load and who they are.
    sts = sess.client("sts")
    try:
        ident = sts.get_caller_identity()
        record("Identity (sts:GetCallerIdentity)", PASS, ident["Arn"])
    except Exception as e:  # noqa: BLE001
        record("Identity (sts:GetCallerIdentity)", *classify(e))
        sys.exit("\nCannot authenticate at all — fix credentials before re-running.")

    # 2. Bedrock model — FUNCTIONAL. Proves the model half of the agent loop.
    def _converse():
        rt = sess.client("bedrock-runtime")
        r = rt.converse(
            modelId=MODEL_ID,
            messages=[{"role": "user", "content": [{"text": "Reply with exactly: OK"}]}],
            inferenceConfig={"maxTokens": 10},
        )
        txt = r["output"]["message"]["content"][0]["text"]
        if "OK" not in txt:
            raise RuntimeError(f"unexpected model reply: {txt!r}")
    safe("Bedrock model invoke (bedrock-runtime:Converse) [FUNCTIONAL]", _converse)

    # AgentCore control-plane client. If boto3 is too old this raises here.
    try:
        cp = sess.client("bedrock-agentcore-control")
    except Exception as e:  # noqa: BLE001
        record("AgentCore control-plane client", *classify(e))
        cp = None

    if cp is not None:
        # 3. Runtime — IAM reachability (full deploy needs a container build, out of scope here).
        safe("AgentCore Runtime (ListAgentRuntimes)", lambda: cp.list_agent_runtimes(maxResults=1))
        # 4. Memory — IAM reachability (no resource created).
        safe("AgentCore Memory (ListMemories)", lambda: cp.list_memories(maxResults=1))
        # 5. Gateway — IAM reachability.
        safe("AgentCore Gateway (ListGateways)", lambda: cp.list_gateways(maxResults=1))
        # 6. Identity service — IAM reachability.
        safe("AgentCore Identity (ListWorkloadIdentities)",
             lambda: cp.list_workload_identities(maxResults=1))
        # 7. Browser tool — IAM reachability.
        safe("AgentCore Browser tool (ListBrowsers)", lambda: cp.list_browsers(maxResults=1))
    else:
        for n in ("Runtime", "Memory", "Gateway", "Identity", "Browser tool"):
            record(f"AgentCore {n}", SKIP, "control-plane client unavailable")

    # 8. Code Interpreter — FUNCTIONAL. Starts a sandbox, runs Python, stops it.
    #    Proves the tool-execution half of the agent loop. Session closed in finally.
    def _code_interpreter():
        dp = sess.client("bedrock-agentcore")
        sid = None
        try:
            s = dp.start_code_interpreter_session(
                codeInterpreterIdentifier=CODE_INTERPRETER_ID,
                name="preflight",
                sessionTimeoutSeconds=120,
            )
            sid = s["sessionId"]
            resp = dp.invoke_code_interpreter(
                codeInterpreterIdentifier=CODE_INTERPRETER_ID,
                sessionId=sid,
                name="executeCode",
                arguments={"language": "python", "code": "print(6*7)"},
            )
            # stream of events; just confirm we got a response object back
            list(resp.get("stream", []))[:1]
        finally:
            if sid:
                try:
                    dp.stop_code_interpreter_session(
                        codeInterpreterIdentifier=CODE_INTERPRETER_ID, sessionId=sid)
                except Exception:  # noqa: BLE001 - cleanup best-effort
                    pass
    safe("AgentCore Code Interpreter (start/invoke/stop) [FUNCTIONAL]", _code_interpreter)

    # 9. Observability — the telemetry sink AgentCore writes to.
    def _logs():
        logs = sess.client("logs")
        logs.describe_log_groups(logGroupNamePrefix="/aws/bedrock-agentcore", limit=1)
    safe("Observability sink (logs:DescribeLogGroups)", _logs)

    # ----------------------------------------------------------------- summary
    print("\n" + "=" * 64)
    counts = {s: sum(1 for _, st, _ in results if st == s) for s in (PASS, DENIED, ERROR, SKIP)}
    print(f"SUMMARY  ✅ {counts[PASS]} pass   🔒 {counts[DENIED]} denied   "
          f"⚠️  {counts[ERROR]} error   ➖ {counts[SKIP]} skip")
    if counts[DENIED]:
        print("\nIAM is missing these permissions (fix, then re-run):")
        for name, st, _ in results:
            if st == DENIED:
                print(f"   • {name}")
    if counts[ERROR]:
        print("\nNon-IAM issues to look at (region / boto3 version / service enablement):")
        for name, st, detail in results:
            if st == ERROR:
                print(f"   • {name}: {detail}")
    if not counts[DENIED] and not counts[ERROR]:
        print("\n🎉 All green — AgentCore is fully working with these credentials.")
    print("=" * 64)
    sys.exit(1 if counts[DENIED] else 0)


if __name__ == "__main__":
    main()
