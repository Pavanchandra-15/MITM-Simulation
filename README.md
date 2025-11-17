# Man-in-the-Middle (MITM) Attack & Defence Simulation  

## A GUI-Based Cybersecurity Mini-Project using Python  
This project demonstrates how a **Man-in-the-Middle (MITM)** attack works and how cryptographic defence mechanisms (AES Encryption + HMAC Authentication) can secure communication.  
It uses a visual, animated, and interactive GUI to show how messages move between Alice, Eve (the attacker), and Bob.  

## Project Overview
This simulation allows users to:

✔ Send messages from Alice → Bob  

✔ Watch Eve intercept, read, and modify insecure messages 

✔ Switch between three modes:  
🔓 **Insecure Mode** – Eve can read & modify  
🚫 **MITM Disabled** – Eve can read but not alter  
🔐 **Secure Mode** – AES Encryption + HMAC prevents MITM attacks

✔ View animated message flow with icons of Alice, Eve, and Bob  

✔ Observe real-time logs inside the MITM panel

---

*This project is ideal for:*

- Network security demonstrations  
- Ethical hacking & cryptography classes  
- Mini-projects/assignments
- Understanding secure vs insecure communication  

## GUI Preview

![GUI](assets/screenshots/GUI.jpeg) SIMPLE GUI
![Insecure Mode](assets/screenshots/Insecure_mode.jpeg) INSECURE MODE
![MITM_off_mode](assets/screenshots/MITM_off_mode.jpeg) MITM OFF MODE 
![Secure Mode](assets/screenshots/Secure_mode.jpeg) SECURE MODE

------

## Features

1. **Insecure Mode (MITM Attack Enabled)**  
    - Eve intercepts all messages
    - Eve modifies phrases (e.g., “Hello Bob” → “Send Money Bob”)
    - Arrows turn RED
    - Modified message bubble animates from Eve → Bob

2. **Secure Mode (AES + HMAC)**  
    - Messages encrypted using AES (ECB Mode)
    - HMAC-SHA256 ensures integrity
    - Eve sees ciphertext only
    - Any modification causes:  
    ```bash
    [TAMPER DETECTED] Message integrity failed!
    ```
    - Arrows turn **GREEN**

3. **MITM Disabled Mode**  
    - Eve can read but cannot modify
    - Arrows turn ORANGE

4. **Real-Time Animation**  
    - Message bubbles move across:
      ```
      Alice → Eve → Bob
      ```
    - Modified messages shown in red
    - Secure messages shown in green

5. Icons for Alice, Eve, Bob
    - Visual clarity using image icons.


## How the Simulation Works

**Message Flow**  
1. Alice sends a message
2. The message is animated across UI
3. Depending on mode:
    - Eve intercepts and modifies
    - Eve intercepts but cannot modify
    - Eve sees encrypted data
4. Bob receives:
    - Tampered data
    - Original message
    - Decrypted secure message

## Cryptography Used

1. AES Encryption  
* Key: 16-byte secret key
* Mode: ECB (for simplicity in a demo)
* Used to secure message confidentiality



2. HMAC-SHA256  
- Ensures message integrity
- Prevents attacker from modifying encrypted text undetected
- Even if Eve alters 1 bit → Bob detects tampering.

## Tech Stack

- Python 3
- Tkinter – GUI framework
- Pillow (PIL) – Image loading
- PyCryptodome – AES encryption + HMAC
- Time-based animations – Smooth visual message movement  

## Project Structure

```
mitm-simulation/
│
├── main.py
├── README.md
│
├── assets/
│   ├── icons/
│   │   ├── alice.png
│   │   ├── eve.png
│   │   ├── bob.png
│   └── screenshots/
│
├── src/
│   ├── network_simulator.py
│   ├── eve.py
│   ├── crypto_utils.py
│
└── ui/
    ├── main_window.py
    ├── chat_frame.py
    ├── mitm_visualizer.py
    └── flow_visualizer.py
```

## Academic Explanation
This project illustrates:  
- How MITM attacks occur in insecure communication
- Why encryption alone is not enough
- The importance of message integrity (HMAC)
- How attackers can intercept and alter unprotected messages
- Why secure protocols require both encryption + authentication

## Contributing
Pull requests and suggestions are welcome!

## Author
Pavanchandra Devang L  
[LinkedIn](https://www.linkedin.com/in/pavanchandra-devang-l-01038616a/)  
[Gmail](mailto:pavanchandradevangl@gmail.com)