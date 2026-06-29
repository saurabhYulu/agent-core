Subject: IAM access needed to deploy on Bedrock AgentCore (acct 714196736074, ap-south-1)

Hi [DevOps],

We're standing up an AI agent on **Amazon Bedrock AgentCore** (Mumbai / ap-south-1) for the
rider-telemetry project. The model side is working, but we're blocked on IAM for AgentCore
itself. Details below so you have everything in one place.

────────────────────────────────────────
WHAT ALREADY WORKS
────────────────────────────────────────
• Account: 714196736074
• Current role: arn:aws:sts::714196736074:assumed-role/BedrockUserAccess/saurabh
• Bedrock model invocation in ap-south-1 — ✅ working, via cross-region inference profiles
  passed directly (e.g. global.anthropic.claude-haiku-4-5-20251001-v1:0). No change needed here.

────────────────────────────────────────
THE BLOCKER
────────────────────────────────────────
The role has NO bedrock-agentcore permissions. Any AgentCore call fails:

  AccessDeniedException — User .../BedrockUserAccess/saurabh is not authorized to perform:
  bedrock-agentcore:ListAgentRuntimes ... because no identity-based policy allows the action

We need two things: (1) caller permissions on our role, and (2) a runtime execution role
that AgentCore assumes on our behalf.

────────────────────────────────────────
(1) CALLER PERMISSIONS  — attach to role BedrockUserAccess
────────────────────────────────────────
Lets us configure, deploy (`agentcore launch`) and invoke agents. `agentcore launch` also
builds + pushes a container image, hence the ECR/CodeBuild lines.

{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AgentCore",
      "Effect": "Allow",
      "Action": [
        "bedrock-agentcore:*",
        "bedrock-agentcore-control:*"
      ],
      "Resource": "*"
    },
    {
      "Sid": "PassExecutionRole",
      "Effect": "Allow",
      "Action": "iam:PassRole",
      "Resource": "arn:aws:iam::714196736074:role/AgentCoreRuntimeExecutionRole",
      "Condition": { "StringEquals": { "iam:PassedToService": "bedrock-agentcore.amazonaws.com" } }
    },
    {
      "Sid": "ContainerBuildPush",
      "Effect": "Allow",
      "Action": [
        "ecr:CreateRepository", "ecr:DescribeRepositories",
        "ecr:GetAuthorizationToken", "ecr:BatchCheckLayerAvailability",
        "ecr:InitiateLayerUpload", "ecr:UploadLayerPart",
        "ecr:CompleteLayerUpload", "ecr:PutImage",
        "codebuild:StartBuild", "codebuild:BatchGetBuilds",
        "logs:GetLogEvents", "logs:DescribeLogGroups", "logs:DescribeLogStreams"
      ],
      "Resource": "*"
    }
  ]
}

(If org policy forbids wildcard actions, scope bedrock-agentcore:* down to the
Create/Get/List/Update/Delete/Invoke AgentRuntime + Memory + Gateway actions — happy to
provide the exact list.)

────────────────────────────────────────
(2) AGENTCORE RUNTIME EXECUTION ROLE  — please create
────────────────────────────────────────
Name: AgentCoreRuntimeExecutionRole

Trust policy (so the AgentCore service can assume it):
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Service": "bedrock-agentcore.amazonaws.com" },
    "Action": "sts:AssumeRole",
    "Condition": { "StringEquals": { "aws:SourceAccount": "714196736074" } }
  }]
}

Permissions policy (what the running agent needs):
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "InvokeBedrockModels",
      "Effect": "Allow",
      "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream", "bedrock:Converse", "bedrock:ConverseStream"],
      "Resource": "*"
    },
    {
      "Sid": "Observability",
      "Effect": "Allow",
      "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents",
                 "xray:PutTraceSegments", "xray:PutTelemetryRecords",
                 "cloudwatch:PutMetricData"],
      "Resource": "*"
    },
    {
      "Sid": "PullImage",
      "Effect": "Allow",
      "Action": ["ecr:GetAuthorizationToken", "ecr:BatchGetImage", "ecr:GetDownloadUrlForLayer"],
      "Resource": "*"
    }
  ]
}

(We'll add AgentCore Memory / Gateway permissions to this role later when we enable those
services — not needed for the first deploy.)

────────────────────────────────────────
WHY / SCOPE NOTES
────────────────────────────────────────
• Region: ap-south-1 (Mumbai) — AgentCore is GA there; chosen for latency + data residency.
• Our role is currently temporary STS creds (BedrockUserAccess) — fine for now; the policy
  above just needs to be attached to that role / its permission set.
• No data leaves the account; AgentCore runs serverless in our account.

SELF-CHECK SCRIPT (so you can verify before handing creds to us)
────────────────────────────────────────
Attached: agentcore_preflight.py — a single self-contained Python file. Run it with YOUR
credentials and it checks every AgentCore service (Runtime, Memory, Gateway, Identity,
Browser, Code Interpreter, Observability) plus a real Bedrock model call, printing
PASS / DENIED / ERROR per capability. It creates no lasting resources.

  pip install -U boto3      # MUST be boto3 >= 1.40 (we tested 1.43; the older 1.34 does
                            # not know the AgentCore service and the script will say so)
  export AGENTCORE_AWS_CREDENTIALS='<the STS JSON blob>'   # or use AWS_PROFILE / AWS_* env vars
  python3 agentcore_preflight.py

The script prints one line per capability:
  PASS    – works (capability + IAM both good)
  DENIED  – AccessDenied: an IAM permission is still missing (this is what to add)
  ERROR   – something else (wrong region, old boto3, service not enabled)
When it prints "🎉 All green", the access is complete and you can hand the credentials over.
For reference, run today against our current role it shows: 2 PASS (identity + model) and
7 DENIED (all AgentCore actions) — exactly the gap this request closes.

────────────────────────────────────────
STEPS (in order)
────────────────────────────────────────
1. Attach the CALLER PERMISSIONS policy (section 1) to role BedrockUserAccess.
2. Create role AgentCoreRuntimeExecutionRole with the trust + permissions policies (section 2).
3. Run agentcore_preflight.py with your own credentials (region ap-south-1).
4. Confirm it prints "🎉 All green", then share the credentials with us.

────────────────────────────────────────
SUMMARY OF WHAT'S NEEDED
────────────────────────────────────────
• 1 policy attached to role BedrockUserAccess (AgentCore + iam:PassRole + ECR/CodeBuild).
• 1 new execution role: AgentCoreRuntimeExecutionRole (trust = bedrock-agentcore.amazonaws.com,
  perms = invoke Bedrock + logs/X-Ray + ECR pull).
• Region: ap-south-1.  Account: 714196736074.  No data leaves the account.

Could you set these up, or let me know what needs scoping down for our guardrails? Happy to
hop on a quick call. Once this lands we can deploy immediately — the agent code is ready.

Thanks,
Saurabh
