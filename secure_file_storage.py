from cryptography.fernet import Fernet

# Generate and save a key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    return key

# Load the saved key
def load_key():
    return open("secret.key", "rb").read()

# Encrypt a file
def encrypt_file(filename, key):
    fernet = Fernet(key)
    with open(filename, "rb") as file:
        original = file.read()
    encrypted = fernet.encrypt(original)
    with open(filename + ".enc", "wb") as enc_file:
        enc_file.write(encrypted)
    print(f"File encrypted: {filename}.enc")

# Decrypt a file
def decrypt_file(filename, key):
    fernet = Fernet(key)
    with open(filename, "rb") as enc_file:
        encrypted = enc_file.read()
    decrypted = fernet.decrypt(encrypted)
    output_file = filename.replace(".enc", "_decrypted")
    with open(output_file, "wb") as dec_file:
        dec_file.write(decrypted)
    print(f"File decrypted: {output_file}")

# Example usage
if __name__ == "__main__":
    key = generate_key()  # Run once to generate a key
    encrypt_file("example.txt", key)
    decrypt_file("example.txt.enc", key)
