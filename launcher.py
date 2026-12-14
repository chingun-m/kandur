import subprocess

from apps import get_apps


def launch(app):
    """Start an app using its AppID."""
    subprocess.Popen(["explorer.exe", f"shell:AppsFolder\\{app['AppID']}"])


def main():
    apps = get_apps()
    print(f"Loaded {len(apps)} apps")

    while True:
        query = input("\nSearch (or 'q' to quit): ").strip().lower()
        if query == "q":
            break

        matches = [app for app in apps if query in app["Name"].lower()]
        if not matches:
            print("No matches")
            continue

        for number, app in enumerate(matches[:9], start=1):
            print(f"  {number}. {app['Name']}")

        choice = input("Pick a number (or Enter to search again): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(matches[:9]):
            launch(matches[int(choice) - 1])


if __name__ == "__main__":
    main()
