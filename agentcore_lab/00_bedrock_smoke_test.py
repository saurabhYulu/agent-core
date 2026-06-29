#!/usr/bin/env python3
"""Smoke test: prove we can invoke a Bedrock model with the provided creds.

This is the foundation the AgentCore agent sits on — AgentCore hosts the *agent*,
Bedrock hosts the *model*. If this works, the model layer is good to go.

Reads STS creds from ../.env (key AWS_CREDENTAILS, a JSON blob). Runs in ap-south-1
(Mumbai) — the role can't ListInferenceProfiles, so we pass the profile ID directly
(apac.* / global.* IDs work; raw model IDs don't). See README §2.
"""
import json
import os
import sys

import boto3

REGION = "ap-south-1"
MODEL_ID = "global.anthropic.claude-haiku-4-5-20251001-v1:0"  # cheap; global cross-region profile


def load_creds(env_path: str) -> dict:
    """Pull the AWS_CREDENTAILS JSON blob out of the .env file."""
    for line in open(env_path):
        if line.startswith("AWS_CREDENTAILS"):
            # value is single-quoted JSON spanning the rest of the file
            raw = open(env_path).read().split("=", 1)[1].strip().strip("'")
            return json.loads(raw)["Credentials"]
    raise SystemExit("AWS_CREDENTAILS not found in .env")


def main() -> None:
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    c = load_creds(env_path)
    client = boto3.client(
        "bedrock-runtime",
        region_name=REGION,
        aws_access_key_id=c["AccessKeyId"],
        aws_secret_access_key=c["SecretAccessKey"],
        aws_session_token=c["SessionToken"],
    )
    resp = client.converse(
        modelId=MODEL_ID,
        messages=[{"role": "user", "content": [{"text": "Reply with exactly: AGENTCORE LAB OK"}]}],
        inferenceConfig={"maxTokens": 20},
    )
    text = resp["output"]["message"]["content"][0]["text"]
    print(f"model={MODEL_ID} region={REGION}")
    print(f"reply: {text}")
    assert "AGENTCORE LAB OK" in text, f"unexpected reply: {text!r}"
    print("✅ Bedrock model path works.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # creds expire hourly — make the failure legible
        print(f"❌ {type(e).__name__}: {e}", file=sys.stderr)
        print("If this is an auth/expiry error, refresh AWS_CREDENTAILS in ../.env", file=sys.stderr)
        sys.exit(1)
