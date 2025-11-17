import tkinter as tk
from src.network_simulator import NetworkSimulator

class ChatFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white")

        self.network = NetworkSimulator()

        tk.Label(self, text="Alice's Message:", bg="white", font=("Arial", 12)).pack(pady=5)

        self.message_entry = tk.Entry(self, font=("Arial", 12), width=40)
        self.message_entry.pack(pady=10)

        self.send_button = tk.Button(self, text="Send", font=("Arial", 12), command=self.send_message)
        self.send_button.pack(pady=10)

        self.output_label = tk.Label(self, text="Bob receives: ", bg="white", font=("Arial", 12))
        self.output_label.pack(pady=20)

    def send_message(self):
        alice_msg = self.message_entry.get()
        bob_msg = self.network.send_message(alice_msg)

        self.output_label.config(text=f"Bob receives: {bob_msg}")
