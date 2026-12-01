import urllib.request
import hashlib
import os

# BLACKHOLEOS DOWNLOAD MANAGER

def calculate_sha256(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def download_update(url, expected_hash):

    filename = "BlackHoleOS_update.zip"
    temporary = filename + ".tmp"

    print("BLACKHOLEOS UPDATE MANAGER")
    print("---------------------------")
    print("Downloading update...")

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "BlackHoleOS-Updater"}
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            with open(temporary, "wb") as file:
                while True:
                    chunk = response.read(65536)

                    if not chunk:
                        break

                    file.write(chunk)

        print("Download completed!")

        actual_hash = calculate_sha256(temporary)

        print("Checking SHA-256...")

        if actual_hash.lower() != expected_hash.lower():
            os.remove(temporary)
            print("SECURITY ERROR: SHA-256 mismatch!")
            return False

        os.replace(temporary, filename)

        print("SHA-256 verified!")
        print("Update is ready.")

        return True

    except Exception as error:
        if os.path.exists(temporary):
            os.remove(temporary)

        print("Download failed:", error)
        return False
