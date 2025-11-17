class Eve:
    def __init__(self):
        self.modify_attack_enabled = True

    def intercept(self, message):
        print("EVE INTERCEPTED:", message)

        intercepted_msg = f"[Eve Intercepted] {message}"

        if self.modify_attack_enabled:
            
            modified = message.replace("Hello", "Send Money")
            modified = modified.replace("Hey", "You owe me money")
            modified = modified.replace("dude", "Give my money back")
            modified = modified.replace("hi", "transfer funds")
            modified = modified.replace("Hi", "TRANSFER FUNDS")
            modified = modified + " [ALTERED BY EVE]"
            return intercepted_msg, modified

        return intercepted_msg, message
