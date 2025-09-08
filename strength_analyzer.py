import re
from zxcvbn import zxcvbn

# Function to check password strength
def check_password_strength(password):
    result = zxcvbn(password)
    print("Password:", password)
    print("Score (0-4):", result['score'])
    print("Feedback:", result['feedback'])

# Function to generate a custom wordlist based on user details
def generate_wordlist(name, dob, pet):
    wordlist = []
    common_patterns = [name, dob, pet, name+dob, pet+dob, name+pet]
    for word in common_patterns:
        wordlist.append(word)
        wordlist.append(word.capitalize())
        wordlist.append(word+"123")
        wordlist.append(word+"@")
    # Write wordlist to file
    with open("custom_wordlist.txt", "w") as f:
        for w in wordlist:
            f.write(w + "\n")
    print("Custom wordlist generated: custom_wordlist.txt")

# Example usage
if __name__ == "__main__":
    check_password_strength("Passw0rd!")
    generate_wordlist("alex", "1998", "tiger")
