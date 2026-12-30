import json
import subprocess


def list_changes():
    result = subprocess.run(["git", "log"], shell=False, capture_output=True)
    return json.loads(result.stdout)
