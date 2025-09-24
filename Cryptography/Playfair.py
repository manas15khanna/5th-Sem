import string

def generate_key_square(key):
    key = key.lower().replace('j', 'i')
    result = []
    for char in key:
        if char not in result and char in string.ascii_lowercase:
            result.append(char)
    for char in string.ascii_lowercase:
        if char == 'j': continue
        if char not in result:
            result.append(char)
    matrix = [result[i*5:(i+1)*5] for i in range(5)]
    return matrix

def preprocess_text(text):
    text = text.lower().replace('j', 'i').replace(' ', '')
    i = 0
    processed = ''
    while i < len(text):
        processed += text[i]
        if i+1 < len(text) and text[i] == text[i+1]:
            processed += 'x'
        elif i+1 < len(text):
            processed += text[i+1]
            i += 1
        i += 1
    if len(processed) % 2 != 0:
        processed += 'x'
    return processed

def find_position(matrix, char):
    for i, row in enumerate(matrix):
        if char in row:
            return i, row.index(char)
    return None

def playfair_encrypt(plaintext, key):
    matrix = generate_key_square(key)
    text = preprocess_text(plaintext)
    ciphertext = ''
    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)
        if row1 == row2:
            ciphertext += matrix[row1][(col1 + 1) % 5]
            ciphertext += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:
            ciphertext += matrix[(row1 + 1) % 5][col1]
            ciphertext += matrix[(row2 + 1) % 5][col2]
        else:
            ciphertext += matrix[row1][col2]
            ciphertext += matrix[row2][col1]
    return ciphertext.upper()

# Example usage
key = "ldrp"
plaintext = input("Enter Plain Text: ")
ciphertext = playfair_encrypt(plaintext, key)
print("Plaintext:", plaintext)
print("Key:", key)
print("Ciphertext:", ciphertext)

