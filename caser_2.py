
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def main():
    key = int(input("key"))
    new_alpha=shift_alpha(key)
    crypto = input("What's the ciphered string")
    print(decrypto(ALPHABET,key,crypto))
def shift_alpha(key):
    ans=""
    ans+=ALPHABET[26-key:]
    ans+=ALPHABET[:26-key]
    return ans
def decrypto(ALPHABET,key,crypto):
    translate = ""
    crypto_upper= crypto.upper()
    for i in range(len(crypto)):
        if crypto_upper[i].isalpha():
            for j in range(len(shift_alpha(key))):
                if crypto_upper[i]== shift_alpha(key)[j]:
                    translate += ALPHABET[j]
        else:
            translate += crypto_upper[i]
    return translate
if __name__ == '__main__':
    main()