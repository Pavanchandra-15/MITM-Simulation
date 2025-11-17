import tkinter as tk
import time
from PIL import Image, ImageTk

class FlowVisualizer(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white", height=150)

        # LOAD ICONS
        
        self.alice_img = Image.open("assets/icons/alice.png").resize((64, 64))
        self.eve_img = Image.open("assets/icons/eve.png").resize((64, 64))
        self.bob_img = Image.open("assets/icons/bob.png").resize((64, 64))

        self.alice_icon = ImageTk.PhotoImage(self.alice_img)
        self.eve_icon = ImageTk.PhotoImage(self.eve_img)
        self.bob_icon = ImageTk.PhotoImage(self.bob_img)
        
        # PLACE ICONS
        
        self.alice = tk.Label(self, image=self.alice_icon, bg="white")
        self.alice.place(x=20, y=50)

        self.eve = tk.Label(self, image=self.eve_icon, bg="white")
        self.eve.place(x=200, y=50)

        self.bob = tk.Label(self, image=self.bob_icon, bg="white")
        self.bob.place(x=380, y=50)

        # ARROWS

        self.arrow1 = tk.Label(self, text="→", font=("Arial", 26), bg="white")
        self.arrow2 = tk.Label(self, text="→", font=("Arial", 26), bg="white")
        self.arrow1.place(x=110, y=65)
        self.arrow2.place(x=295, y=65)

        # MESSAGE BUBBLE
        
        self.message_label = tk.Label(
            self,
            text="",
            bg="#d9edf7",
            fg="black",
            font=("Arial", 10),
            relief="solid",
            padx=5,
            pady=3
        )
        self.message_label.place_forget()


    # ANIMATION FOR MESSAGE BUBBLE

    def animate_message(self, text, color="black"):
        self.message_label.config(text=text, fg=color)
        self.message_label.place(x=20, y=20)

        for x in range(20, 450, 5):
            self.message_label.place(x=x, y=20)
            self.update()
            time.sleep(0.01)

    # CHANGE ARROW COLOR

    def set_arrow_color(self, color):
        self.arrow1.config(fg=color)
        self.arrow2.config(fg=color)
