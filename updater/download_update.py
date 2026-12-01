import urllib.request
import json

# BlackHoleOS UPDATE CENTER

VERSION_URL = "https://raw.githubusercontent.com/shH-bit/BlackHoleOS/main/version.json"


def get_local_version():
    try:
        with open("version.json", "r") as file:
            data = json.load(file)

        return data["version"]

    except Exception as error:
        print("Could not read local version:", error)
        return None


def get_online_version():
    try:
        with urllib.request.urlopen(VERSION_URL, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        return data["version"]

    except Exception as error:
        print("Could not check GitHub:", error)
        return None


def check_for_updates():
    local = get_local_version()
    online = get_online_version()

    if local is None or online is None:
        print("Update check failed.")
        return

    print("BlackHoleOS Update Center")
    print("-------------------------")
    print("Installed version:", local)
    print("Latest version:", online)

    if local != online:
        print("An update may be available!")
        return True

    print("BlackHoleOS is up to date!")
    return False


if __name__ == "__main__":
    check_for_updates()

