# Simple Caesar Cipher Encryption Tool
# Beginner-friendly project by Audrey Watchiba

def encrypt(message, shift):
    result = ""
    for char in message:
        if char.isalpha():
            # Shift letters
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            # Keep spaces & punctuation the same
            result += char
    return result

def decrypt(message, shift):
    # Decrypting is just shifting backwards
    return encrypt(message, -shift)

def main():
    print("=== Python Encryption Tool (Caesar Cipher) ===")
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            msg = input("Enter the message to encrypt: ")
            shift = int(input("Enter shift number (1-25): "))
            encrypted = encrypt(msg, shift)
            print("\n🔐 Encrypted Message:", encrypted)

        elif choice == "2":
            msg = input("Enter the message to decrypt: ")
            shift = int(input("Enter shift number (1-25): "))
            decrypted = decrypt(msg, shift)
            print("\n🔓 Decrypted Message:", decrypted)

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("❌ Invalid option. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()
