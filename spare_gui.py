import tkinter as tk
from tkinter import messagebox

phishing_keywords = [
    "urgent", "verify", "login", "password", "click here", "act now", "limited time",
    "account suspended", "bank", "confirm", "reset", "update your info", "win", "free"
]

class SparePhishingDetector:
    def __init__(self, root):
        self.root = root
        self.root.title("Spare - Phishing Detection Tool")
        self.root.geometry("700x400")

        self.label = tk.Label(root, text="Enter the Email/Message to Analyze:", font=("Arial", 14))
        self.label.pack(pady=10)

        self.text_area = tk.Text(root, height=10, width=80, font=("Arial", 12))
        self.text_area.pack(pady=10)

        self.detect_btn = tk.Button(root, text="Detect Phishing", command=self.detect_phishing, width=25, bg="blue", fg="white", font=("Arial", 12))
        self.detect_btn.pack(pady=10)

        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

    def detect_phishing(self):
        message = self.text_area.get("1.0", tk.END).lower()
        hits = [word for word in phishing_keywords if word in message]

        if hits:
            warning = f"⚠️ Potential Phishing Detected!\nSuspicious keywords found: {', '.join(hits)}"
            self.result_label.config(text=warning, fg="red")
        else:
            self.result_label.config(text="✅ This message looks safe.", fg="green")


if __name__ == "__main__":
    root = tk.Tk()
    app = SparePhishingDetector(root)
    root.mainloop()
