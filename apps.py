import json
import subprocess


def get_apps():
    """Ask Windows for every app in the Start Menu and return them as a list."""
    command = (
        "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; "
        "Get-StartApps | ConvertTo-Json"
    )
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    data = json.loads(result.stdout)

    # If there's only one app, PowerShell returns a single object, not a list
    if isinstance(data, dict):
        data = [data]

    return sorted(data, key=lambda app: app["Name"].lower())


if __name__ == "__main__":
    for app in get_apps():
        print(app["Name"])
