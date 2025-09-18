import customtkinter as ctk

# Caesar Cipher Function
def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            if mode == "encrypt":
                result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
            else:
                result += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            result += char
    return result

# Handler for Encrypt/Decrypt
def process_text():
    text = text_box.get("1.0", "end-1c").strip()
    if not text:
        result_label.configure(text="Please enter some text.", text_color="red")
        return

    try:
        shift = int(shift_entry.get())
        if shift < 0 or shift > 25:
            raise ValueError
    except ValueError:
        result_label.configure(text="Shift must be a number between 0-25.", text_color="red")
        return

    mode = mode_var.get()
    output = caesar_cipher(text, shift, mode)
    result_label.configure(text=f"Result ({mode}ed):\n{output}", text_color="lightgreen")

# ---- UI Setup ----
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Caesar Cipher Tool")
app.geometry("500x450")

title_label = ctk.CTkLabel(app, text="🔐 Caesar Cipher Encryption/Decryption", font=("Arial", 18, "bold"))
title_label.pack(pady=15)

# Textbox for message
text_box = ctk.CTkTextbox(app, width=400, height=100)
text_box.pack(pady=10)

# Shift entry
shift_entry = ctk.CTkEntry(app, placeholder_text="Enter Shift Value (0-25)")
shift_entry.pack(pady=10)

# Encrypt / Decrypt option
mode_var = ctk.StringVar(value="encrypt")
encrypt_radio = ctk.CTkRadioButton(app, text="Encrypt", variable=mode_var, value="encrypt")
decrypt_radio = ctk.CTkRadioButton(app, text="Decrypt", variable=mode_var, value="decrypt")
encrypt_radio.pack()
decrypt_radio.pack()

# Run button
run_button = ctk.CTkButton(app, text="Run", command=process_text)
run_button.pack(pady=15)

# Result label
result_label = ctk.CTkLabel(app, text="", font=("Arial", 14), wraplength=450, justify="left")
result_label.pack(pady=20)

app.mainloop()
