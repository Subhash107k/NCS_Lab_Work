def caesar_cipher(text, key, mode="encrypt"):
    """Encrypt or decrypt text using the Caesar Cipher algorithm."""
    result = ""
    shift = key if mode == "encrypt" else -key

    for char in text:
        if char.isalpha():
            # ASCII base for uppercase ('A'=65) or lowercase ('a'=97)
            base = ord('A') if char.isupper() else ord('a')
            # Apply modular shift: (P + K) mod 26 or (C - K) mod 26
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result += shifted_char
        else:
            # Preserve non-alphabetic characters unchanged
            result += char

    return result


# User input for original message and secret key
message = input("Enter the original message: ")
key = int(input("Enter the secret key (shift value): "))

# Encryption
encrypted_message = caesar_cipher(message, key, mode="encrypt")

# Decryption
decrypted_message = caesar_cipher(encrypted_message, key, mode="decrypt")

# Output statements
print("\nOriginal Message:", message)
print("Encrypted Message:", encrypted_message)
print("Decrypted Message:", decrypted_message)
