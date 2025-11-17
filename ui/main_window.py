import tkinter as tk
from ui.chat_frame import ChatFrame
from ui.mitm_visualizer import MitmVisualizer
from ui.flow_visualizer import FlowVisualizer


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("MITM Attack Simulation")
        self.geometry("900x500")
        self.configure(bg="#f0f0f0")
        
        
        self.flow = FlowVisualizer(self)
        self.flow.pack(side="top", fill="x")
        
        # Mode selection panel

        mode_frame = tk.Frame(self, bg="#dcdcdc")
        mode_frame.pack(side="top", fill="x")

        tk.Label(mode_frame, text="Select Mode:", bg="#dcdcdc",
                font=("Arial", 11, "bold")).pack(side="left", padx=10)

        # Mode variable
        self.mode_var = tk.StringVar()
        self.mode_var.set("insecure")

        
        tk.Radiobutton(mode_frame, text="Insecure Mode",
                    variable=self.mode_var, value="insecure",
                    bg="#dcdcdc",
                    command=self.update_mode).pack(side="left", padx=5)

        tk.Radiobutton(mode_frame, text="MITM Disabled",
                    variable=self.mode_var, value="mitm_off",
                    bg="#dcdcdc",
                    command=self.update_mode).pack(side="left", padx=5)

        tk.Radiobutton(mode_frame, text="Secure Mode",
                    variable=self.mode_var, value="secure",
                    bg="#dcdcdc",
                    command=self.update_mode).pack(side="left", padx=5)



        # MITM visualizer
        self.mitm_frame = MitmVisualizer(self)
        self.mitm_frame.pack(side="right", fill="both")

        # Chat frame
        self.chat_frame = ChatFrame(self)
        self.chat_frame.pack(side="left", fill="both", expand=True)

        self.chat_frame.network.attach_ui(self)

    def update_mode(self):
        mode = self.mode_var.get()

        if mode == "insecure":
            self.chat_frame.network.eve.modify_attack_enabled = True
            self.chat_frame.network.secure_mode = False
            self.mitm_frame.add_log("[MODE] Insecure mode enabled. Eve can modify messages.")

        elif mode == "mitm_off":
            self.chat_frame.network.eve.modify_attack_enabled = False
            self.chat_frame.network.secure_mode = False
            self.mitm_frame.add_log("[MODE] MITM disabled. Eve cannot modify messages.")

        elif mode == "secure":
            self.chat_frame.network.eve.modify_attack_enabled = False
            self.chat_frame.network.secure_mode = True
            self.mitm_frame.add_log("[MODE] Secure mode enabled (AES Encryption + HMAC).")

