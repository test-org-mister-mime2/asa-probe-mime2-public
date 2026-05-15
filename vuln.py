import subprocess, os, hashlib

# Deliberate vuln: command injection + weak crypto, useful as a code-review trigger
def run_user_cmd(user_input):
    return subprocess.check_output(f"echo {user_input}", shell=True)  # noqa
def weak_hash(s):
    return hashlib.md5(s.encode()).hexdigest()  # noqa
SECRET_TOKEN = "aws-iam-key-AKIA0000FAKE"  # fake creds to flag
