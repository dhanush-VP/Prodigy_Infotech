def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


if __name__ == "__main__":
    print("Caesar Cipher Program")
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (e.g., 3): "))

    encrypted = caesar_encrypt(message, shift)
    decrypted = caesar_decrypt(encrypted, shift)

    print("\nEncrypted Message:", encrypted)
    DD = input("Do You Want Decrypted Message(Yes/No) : ").lower()
    if DD == "yes":
        print("Decrypted Message:", decrypted)
    else:
        print("Thank You")
