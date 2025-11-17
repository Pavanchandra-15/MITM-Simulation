from src.eve import Eve

class NetworkSimulator:
    def __init__(self):
        self.eve = Eve()
        self.ui = None
        self.secure_mode = False

    def attach_ui(self, ui_ref):
        self.ui = ui_ref

    def send_message(self, msg):

        # ANIMATE ORIGINAL MESSAGE FROM ALICE TO EVE
        
        if self.ui:
            self.ui.flow.animate_message(msg, color="black")

        
        # SECURE MODE (AES + HMAC)
        
        if self.secure_mode:
            from src.crypto_utils import encrypt_message, generate_hmac, decrypt_message, verify_hmac

            encrypted = encrypt_message(msg)
            msg_hmac = generate_hmac(msg)

            combined = encrypted + "::" + msg_hmac

            if self.ui:
                self.ui.mitm_frame.add_log(f"[Encrypted Sent] {combined}")
                self.ui.flow.set_arrow_color("green")

            # Eve intercepts encrypted message
            intercepted_text, modified_msg = self.eve.intercept(combined)

            if self.ui:
                self.ui.mitm_frame.add_log(intercepted_text)

            # Parse encrypted::hmac format
            try:
                encrypted_part, received_hmac = modified_msg.split("::")
            except:
                return "[ERROR] Message corrupted!"

            # Decrypt
            decrypted = decrypt_message(encrypted_part)

            
            if verify_hmac(decrypted, received_hmac):
                
                if self.ui:
                    self.ui.flow.animate_message(decrypted, color="green")
                return decrypted

            else:
                
                if self.ui:
                    self.ui.flow.animate_message("[TAMPER DETECTED]", color="red")
                return "[TAMPER DETECTED] Message integrity failed!"

        # INSECURE MODE (MITM attack possible)
        
        intercepted_text, modified_msg = self.eve.intercept(msg)

        if self.ui:
            # Eve is active → arrows turn red
            self.ui.flow.set_arrow_color("red")

            self.ui.mitm_frame.add_log(intercepted_text)

            # If Eve modified the message
            if modified_msg != msg:
                self.ui.mitm_frame.add_log(f"[Eve Modified] {modified_msg}")

                # Animate modified message from Eve to Bob
                self.ui.flow.animate_message(modified_msg, color="red")

            else:
                self.ui.mitm_frame.add_log("[No modification]")

        return modified_msg
