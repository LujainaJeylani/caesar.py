import sys

def encrypt(plain, shift):
    encrypted = ""  
    for char in plain:
        if char.isalpha():
            new = ord(char) + shift
            # handle lowercase wrap-around
            if char.islower():
                if new > ord('z'):
                    new -= 26
            # handle uppercase wrap-around
            elif char.isupper():
                if new > ord('Z'):
                    new -= 26
            Letter = chr(new)
            encrypted += Letter
        else:
            encrypted += char  # keep spaces and punctuation
    print("Your cipher is: " + encrypted)
    return encrypted


def decrypt(plain, shift):
    decrypted = ""  
    for char in plain:
        if char.isalpha():
            old = ord(char) - shift
            # handle lowercase wrap-around
            if char.islower():
                if old < ord('a'):
                    old += 26
            # handle uppercase wrap-around
            elif char.isupper():
                if old < ord('A'):
                    old += 26
            OGletter = chr(old)
            decrypted += OGletter
        else:
            decrypted += char  # keep spaces and punctuation
    print("Your plaintext is: " + decrypted)
    return decrypted

option = input("Would you like to encrypt(1) or decrypt?(2)  ")
shift_input = input("What is your shift? ")
if not shift_input.isdigit():
    print("Pick a number")
    sys.exit()
shift = int(shift_input)


if option == "1":
    plain = input("What would you like to encrypt?")
    encrypt(plain,shift)
elif option == "2":
    plain = input("What would you like to decrypt?")
    decrypt(plain,shift)
else:
    print("Follow the instructions.")
