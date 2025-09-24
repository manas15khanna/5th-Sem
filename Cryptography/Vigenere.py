alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def encrypt_vigenere(msg, key):
    key = key.upper()
    msg = msg.upper()
    encrypted = ""
    key_index = 0

    for char in msg:
        if char in alphabet:
            plain_char_pos = alphabet.index(char)
            key_char_pos = alphabet.index(key[key_index % len(key)])
            
            total = (plain_char_pos + key_char_pos) % 26
            
            encrypted += alphabet[total]
            
            key_index += 1
        else:
            encrypted += char
    return encrypted

text_to_encrypt = "HELLO, WORLD!"
key = "KEY"

encrypted_text = encrypt_vigenere(text_to_encrypt, key)
print(f"Original Text: {text_to_encrypt}")
print(f"Encrypted Text: {encrypted_text}")
