"""
File: caesar.py
Name:
------------------------------
This program demonstrates the idea of caesar cipher.
Users will be asked to input a number to produce shifted
ALPHABET as the cipher table. After that, any strings typed
in will be encrypted.
"""


# This constant shows the original order of alphabetic sequence.
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def main():
    """
    TODO:
    """
    secret_number = int(input("Secret_number"))
    crypto= input("What's the ciphered string")
    print(decryto(crypto,secret_number,ALPHABET))

def caser(secret_number):
    """build the corresponding relation between Alphabet and caser"""
    deferred = ""  # store the deferred alphabet
    pull = ""  # Store the letters that pulled forward

    for i in range(len(ALPHABET) - secret_number, len(ALPHABET)):
        ch = ALPHABET[i]
        deferred += ch

    for i in range(len(ALPHABET) - secret_number):
        ch = ALPHABET[i]
        pull += ch
    caser = deferred + pull
    return caser

def decryto(crypto,secret_number,ALPHABET):
    #input is caser code
    #output is normal alphabet
    translate = ""
    upper_crypto = crypto.upper()
    for i in range(len(crypto)):
        if crypto[i].isalpha():
            for j in range(len(caser(secret_number))):
                if upper_crypto[i] == caser(secret_number)[j]:
                    translate += ALPHABET[j]
        else:
            translate += upper_crypto[i]
    return translate



# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
