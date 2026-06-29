# agentcore_lab

Experiment space for **Amazon Bedrock AgentCore** + **Bedrock** foundation models,
in service of the Rider 360° Telemetry Intelligence project (agent over Yulu event logs).

Account `714196736074` · role `BedrockUserAccess/saurabh`.

**Region:** AgentCore is available in **ap-south-1 (Mumbai)** — Runtime, Memory, Gateway,
Identity, Built-in Tools, Observability, Policy, Evaluations all ✓ ([region matrix](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html)).
For this India workload Mumbai is the natural home (latency + data residency), and model
invoke there **works today** — the role can't `ListInferenceProfiles`, so you pass the
profile ID **directly** (`apac.*` / `global.*`; raw model IDs are rejected). Verified IDs
in §2. So agent + models can both live in ap-south-1; only the AgentCore IAM grant remains.

---

## 0. One framing correction (read this first)

> "We will use AgentCore to host our models using Bedrock."

Not quite — and the distinction drives everything below:

- **Bedrock hosts the *model*.** Claude, Nova, etc. are served by Bedrock. You call them
  with `bedrock-runtime converse`. AgentCore does **not** serve model weights.
- **AgentCore hosts the *agent*** — the code that loops around the model: calls tools,
  keeps memory, enforces auth, runs in an isolated sandbox, emits traces. It is
  serverless infra for the *agentic loop*, model-agnostic and framework-agnostic.

So the real architecture is: **your agent code (Strands/LangGraph/custom) → runs on
AgentCore Runtime → which calls Bedrock for the model → and AgentCore's other services
for memory/tools/identity/observability.**

---

## 1. What AgentCore actually gives you

Modular services — use any subset, independently or together (per AWS devguide):

| Service | What it does | Why we'd want it for Rider 360° |
|---|---|---|
| **Runtime** | Serverless, session-isolated microVM to deploy & scale an agent. Fast cold start, long-running async support, built-in identity. Bring a container. | Host the telemetry agent without managing servers. One session per analyst query, isolated. |
| **Memory** | Short-term (multi-turn) + long-term (cross-session) memory stores, shareable across agents. | Remember a rider/bike's prior context across questions; accumulate learned facts about event semantics. |
| **Gateway** | Turns APIs / Lambda / OpenAPI / existing MCP servers into MCP tools for the agent, with auth. | Wrap our event-log query endpoint + the `docs/` catalog as governed tools the agent calls. |
| **Identity** | Agent identity & access mgmt; works with Cognito/Okta/Entra/Auth0. | Control who can run the agent and what it can reach. |
| **Code Interpreter** | Sandboxed Python/JS execution. | Let the agent run ad-hoc pandas/SQL post-processing on query results safely. |
| **Browser** | Managed headless browser (Playwright/BrowserUse). | Probably not needed for us. |
| **Observability** | OpenTelemetry traces of every agent step, in CloudWatch. | Debug/inspect the agent's reasoning + tool calls in prod. |
| **Harness** | Managed agent loop — define model+prompt+tools in one API call, runs in a microVM. The fastest "just give me an agent" path. | Quickest way to stand up a first working agent before we hand-build a Strands one. |
| *Also:* Payments, Evaluations, Optimization, Policy, Registry | x402 payments, automated agent eval, A/B prompt tuning, Cedar guardrails, org-wide tool catalog. | Later, if/when we productionize. |

The SDK (`bedrock-agentcore`, installed v1.2.0) wraps your agent in `BedrockAgentCoreApp`
and an `@app.entrypoint` handler; the `agentcore` CLI (starter toolkit v0.2.9, installed)
does `configure` / `launch` to deploy it to Runtime. Framework-agnostic: Strands, LangGraph,
CrewAI, LlamaIndex, or plain Python.

---

## 2. What we verified in THIS account today (2026-06-26)

Probed live with the provided STS creds. Results:

| Check | Result |
|---|---|
| `sts get-caller-identity` | ✅ role `BedrockUserAccess/saurabh`, acct `714196736074` |
| `bedrock list-foundation-models` (ap-south-1) | ✅ rich catalog — Claude Opus 4.8, Sonnet 4.6, Haiku 4.5, Nova 2, Llama, Mistral, Qwen, etc. |
| Model invoke `converse` in **ap-south-1** via explicit profile IDs | ✅ **works** — verified `global.anthropic.claude-haiku-4-5-20251001-v1:0`, `global.anthropic.claude-sonnet-4-6`, `global.amazon.nova-2-lite-v1:0`, `apac.amazon.nova-lite-v1:0`, `apac.anthropic.claude-sonnet-4-20250514-v1:0` |
| Model invoke in ap-south-1 with **raw** model ID or `ListInferenceProfiles` | ❌ rejected — must pass an `apac.*`/`global.*` profile ID directly (no listing) |
| Model invoke in us-west-2 / us-east-1 via `us.` profiles | ✅ also works (fallback region) |
| AgentCore service availability in ap-south-1 | ✅ per AWS region matrix (Runtime/Memory/Gateway/Identity/Tools/Observability) — availability is fine; only our IAM + the ap-south-1 inference profile are missing |
| `bedrock-agentcore-control:ListAgentRuntimes` (all regions) | ❌ **AccessDenied** — role has **no `bedrock-agentcore:*` permissions** |

### Two blockers to clear before we can deploy an agent

1. **IAM is Bedrock-only.** The role can call models but has zero AgentCore permissions.
   To deploy/operate AgentCore we need `bedrock-agentcore:*` + `bedrock-agentcore-control:*`
   added, **plus a separate AgentCore execution role** the Runtime assumes.
2. **Temp creds.** These STS creds expire hourly (this batch: 07:30Z). For real iteration
   set up a refreshable profile (SSO or longer assume-role) — see below.

Until #1 is fixed we can build & test the *agent logic locally* (calling Bedrock directly),
then deploy to Runtime once perms land.

---

## 3. Working path today: call Bedrock directly

`00_bedrock_smoke_test.py` is the proof — it loads creds from `../.env`, calls Converse in
us-west-2, and prints the reply. This is the foundation the agent will sit on.

```bash
cd agentcore_lab
python3 00_bedrock_smoke_test.py
```

---

## 3b. Preflight / health check for DevOps

`agentcore_preflight.py` is a single self-contained file the account owner runs with THEIR
creds to confirm every AgentCore capability works before handing access to us. Checks
Runtime/Memory/Gateway/Identity/Browser/Code-Interpreter/Observability + a real model call,
printing PASS / 🔒DENIED / ⚠️ERROR each. Creates no lasting resources. Needs recent boto3.

```bash
pip install -U boto3
export AGENTCORE_AWS_CREDENTIALS='<STS JSON blob>'   # or AWS_PROFILE / AWS_* env vars
python3 agentcore_preflight.py
```

Validated: with our Bedrock-only role it correctly shows 2 PASS / 7 DENIED; op names all
resolve under boto3 ≥ 1.43 (clean AccessDenied, not errors). Goes with `IAM_REQUEST_EMAIL.md`.

## 4. Reference sources

- SDK: https://github.com/aws/bedrock-agentcore-sdk-python
- Starter toolkit / samples: https://github.com/awslabs/agentcore-samples
- Getting started: https://github.com/aws-samples/sample-getting-started-with-amazon-agentcore
- Multi-agent orchestration solution: https://github.com/aws-solutions-library-samples/guidance-for-multi-agent-orchestration-using-bedrock-agentcore-on-aws
- Docs: https://docs.aws.amazon.com/bedrock-agentcore/

---

## 5. Suggested next steps (pick when ready)

1. **Get IAM unblocked** — ask the account owner for `bedrock-agentcore:*` + an execution role.
2. **Build the agent locally** with Strands, model = Claude on Bedrock (us-west-2), tools =
   our event-log query endpoint wrapped via Gateway (or local function for now).
3. **`agentcore configure` + `launch`** to deploy to Runtime once #1 lands.
4. Add **Memory** for rider/bike context and **Observability** to inspect runs.
