def caesar(text, shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    result = ''

    for char in text:
        if char in alphabet:
            index = alphabet.index(char)
            new_index = (index + shift) % 26
            result += alphabet[new_index]
        else:
            result += char 

    return result

text = input("Enter Lowercase Text: ")
shift = int(input("Enter Shifting Number: "))

print("Decrypted Text: ", text)
print("Shifting Text by: ", shift)
print("Encrypted Text: ", caesar(text, shift))
