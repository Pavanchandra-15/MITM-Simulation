import tkinter as tk

class MitmVisualizer(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#e8e8e8", width=300)

        tk.Label(
            self,
            text="MITM Visualizer (Eve)",
            bg="#e8e8e8",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        self.log = tk.Text(self, height=20, width=40, font=("Consolas", 10))
        self.log.pack(padx=10, pady=10, fill="both", expand=True)

        #log to see if panel working properly
        self.add_log("MITM Panel Initialized")

    def add_log(self, text):
        self.log.insert(tk.END, text + "\n")
        self.log.see(tk.END)
