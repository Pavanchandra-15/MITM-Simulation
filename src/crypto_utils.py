from Crypto.Cipher import AES
import base64, hashlib, hmac

SECRET_KEY = b"0123456789abcdef"   # AES key
HMAC_KEY   = b"mysecret-hmac-key"  # HMAC key

def pad(text):
    while len(text) % 16 != 0:
        text += " "
    return text


# AES Encryption

def encrypt_message(message):
    cipher = AES.new(SECRET_KEY, AES.MODE_ECB)
    padded = pad(message)
    encrypted_bytes = cipher.encrypt(padded.encode())
    encrypted_b64 = base64.b64encode(encrypted_bytes).decode()
    return encrypted_b64


# AES Decryption

def decrypt_message(cipher_text):
    cipher = AES.new(SECRET_KEY, AES.MODE_ECB)
    decoded = base64.b64decode(cipher_text)
    decrypted = cipher.decrypt(decoded).decode().rstrip()
    return decrypted


# HMAC AUTHENTICATION

def generate_hmac(message):
    return hmac.new(HMAC_KEY, message.encode(), hashlib.sha256).hexdigest()

def verify_hmac(message, received_hmac):
    return hmac.new(HMAC_KEY, message.encode(), hashlib.sha256).hexdigest() == received_hmac
