import tkinter as tk
import threading
import urllib.request
import json

VERSION_URL = "https://raw.githubusercontent.com/shH-bit/BlackHoleOS/main/version.json"

BG = "#050508"
PURPLE = "#8b5cf6"
WHITE = "#ffffff"
GREY = "#888888"


class UpdateCenter:

    def __init__(self, root):
        self.root = root

        root.title("BlackHoleOS Update Center")
        root.geometry("700x500")
        root.configure(bg=BG)
        root.resizable(False, False)

        tk.Label(
            root,
            text="BLACKHOLEOS",
            font=("Arial", 30, "bold"),
            fg=PURPLE,
            bg=BG
        ).pack(pady=(35, 5))

        tk.Label(
            root,
            text="UPDATE CENTER",
            font=("Arial", 12),
            fg=GREY,
            bg=BG
        ).pack()

        self.status = tk.Label(
            root,
            text="Ready to check for updates.",
            font=("Arial", 13),
            fg=WHITE,
            bg=BG
        )
        self.status.pack(pady=45)

        self.version_label = tk.Label(
            root,
            text="Installed version: Loading...",
            font=("Arial", 11),
            fg=GREY,
            bg=BG
        )
        self.version_label.pack(pady=5)

        self.latest_label = tk.Label(
            root,
            text="Latest version: Unknown",
            font=("Arial", 11),
            fg=GREY,
            bg=BG
        )
        self.latest_label.pack(pady=5)

        self.button = tk.Button(
            root,
            text="CHECK FOR UPDATES",
            command=self.check_updates,
            font=("Arial", 12, "bold"),
            bg=PURPLE,
            fg=WHITE,
            activebackground="#6d28d9",
            relief="flat",
            padx=25,
            pady=12
        )
        self.button.pack(pady=45)

        self.check_updates()

    def check_updates(self):
        self.button.config(state="disabled")
        self.status.config(text="Checking GitHub...")

        threading.Thread(
            target=self.fetch_versions,
            daemon=True
        ).start()

    def fetch_versions(self):
        try:
            with open("version.json", "r") as file:
                local = json.load(file)["version"]

            with urllib.request.urlopen(
                VERSION_URL,
                timeout=10
            ) as response:
                online_data = json.loads(
                    response.read().decode("utf-8")
                )

            online = online_data["version"]

            self.root.after(
                0,
                lambda: self.show_result(local, online)
            )

        except Exception as error:
            self.root.after(
                0,
                lambda: self.show_error(str(error))
            )

    def show_result(self, local, online):
        self.version_label.config(
            text=f"Installed version: {local}"
        )

        self.latest_label.config(
            text=f"Latest version: {online}"
        )

        if local == online:
            self.status.config(
                text="BlackHoleOS is up to date!",
                fg="#22c55e"
            )
        else:
            self.status.config(
                text="A new version may be available!",
                fg=PURPLE
            )

        self.button.config(state="normal")

    def show_error(self, error):
        self.status.config(
            text="Could not connect to GitHub.",
            fg="#ff4444"
        )

        print("Update error:", error)
        self.button.config(state="normal")


if __name__ == "__main__":
    root = tk.Tk()
    app = UpdateCenter(root)
    root.mainloop()
