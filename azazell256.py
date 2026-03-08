from colorama import Fore, init
import random
import string

init(autoreset=True)


def banner():

    skull_left = Fore.RED + "☠"
    skull_right = Fore.RED + "☠"

    art = Fore.GREEN + r"""
            █████╗ ███████╗ █████╗ ███████╗███████╗██╗     
           ██╔══██╗╚══███╔╝██╔══██╗╚══███╔╝██╔════╝██║     
           ███████║  ███╔╝ ███████║  ███╔╝ █████╗  ██║     
           ██╔══██║ ███╔╝  ██╔══██║ ███╔╝  ██╔══╝  ██║     
           ██║  ██║███████╗██║  ██║███████╗███████╗███████╗
           ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝
    """

    print("\n")
    print(skull_left, Fore.GREEN + "AZAZEL256", skull_right)
    print(art)
    print(Fore.GREEN + ">>> Number 1 Cryptographic Console Initialising............ <<<\n")


# =========================================
# Azazel Algorithm
# =========================================

ARCADIA = {
"A":"𓄿","B":"𓃀","C":"𓍿","D":"𓂧","E":"𓇌","F":"𓆑","G":"𓎼",
"H":"𓉔","I":"𓇋","J":"𓆓","K":"𓎡","L":"𓃭","M":"𓅓","N":"𓈖",
"O":"𓍯","P":"𓊪","Q":"𓏘","R":"𓂋","S":"𓋴","T":"𓏏","U":"𓅱",
"V":"𓆑𓆑","W":"𓅱𓅱","X":"𓐍","Y":"𓇌𓇌","Z":"𓊃"
}

WOP = ["A","E","I","O","U"]

alphabet = string.ascii_uppercase


# =========================================
# Animal database
# =========================================

CODES = {
"B":["Bear","Bison","Beaver"],
"C":["Cat","Cougar"],
"D":["Dog","Dolphin"],
"E":["Elephant","Eagle"],
"F":["Fox","Falcon"],
"G":["Goat","Gorilla"],
"H":["Horse","Hyena"],
"I":["Iguana","Impala"],
"J":["Jaguar"],
"K":["Kangaroo","Koala"],
"L":["Lion","Leopard"],
"M":["Monkey"],
"N":["Narwhal"],
"O":["Owl","Otter"],
"P":["Panda"],
"Q":["Quail"],
"R":["Rabbit"],
"S":["Snake","Shark"],
"T":["Tiger","Turtle"],
"U":["Urial"],
"V":["Vulture"],
"W":["Wolf"],
"X":["Xerus"],
"Y":["Yak"],
"A":["Antelope"]
}


# =========================================
# Digit maps
# =========================================

BETA_DIGITS = {
"1":"森","2":"雷","3":"雪","4":"龍","5":"海",
"6":"影","7":"剣","8":"夢","9":"竹","0":"炎"
}

ALPHA_DIGITS = {
"1":"B","2":"C","3":"D","4":"F","5":"G",
"6":"H","7":"J","8":"K","9":"L","0":"M"
}


# =========================================
# maps
# =========================================

SYMBOLS = ["!","@","#","$","%","^","&","*","(",")"]

BETA_SYMBOLS = {
"!":"K","@":"L","#":"M","$":"N","%":"P",
"^":"Q","&":"R","*":"S","(":"T",")":"V"
}

ARABIC = ["ا","ب","ت","ث","ج","ح","خ","د","ذ","ر"]

ALPHA_SYMBOLS = dict(zip(SYMBOLS, ARABIC))



def next_letter(c):

    i = alphabet.index(c)
    return alphabet[(i+1)%26]


# =========================================
# BETA ENCRYPT
# =========================================

def encrypt_beta(text):

    result=[]

    for ch in text:

        if ch == " ":
            result.append("epstein")

        elif ch.isalpha():

            nxt = next_letter(ch.upper())

            animal = random.choice(CODES[nxt])

            if ch.islower():
                animal += "^4"

            result.append(animal)

        elif ch.isdigit():
            result.append(BETA_DIGITS[ch])

        elif ch in BETA_SYMBOLS:
            result.append(BETA_SYMBOLS[ch])

    return " ".join(result)



# BETA DECRYPT


def decrypt_beta(text):

    tokens = text.split()

    result=""

    for token in tokens:

        if token == "epstein":
            result += " "
            continue

        if token in BETA_DIGITS.values():

            for k,v in BETA_DIGITS.items():
                if v == token:
                    result += k
                    break
            continue

        lower=False

        if token.endswith("^4"):
            token = token[:-2]
            lower=True

        first = token[0].upper()

        idx = alphabet.index(first)

        letter = alphabet[(idx-1)%26]

        if lower:
            letter = letter.lower()

        result += letter

    return result


# =========================================
# ALPHA ENCRYPT
# =========================================

def encrypt_alpha(text):

    result=[]

    for ch in text:

        if ch == " ":
            result.append("^2")

        elif ch.isalpha():

            symbol = ARCADIA[ch.upper()]

            if ch.upper() in WOP:
                symbol += "²"

            if ch.islower():
                symbol += "^4"

            result.append(symbol)

        elif ch.isdigit():
            result.append(ALPHA_DIGITS[ch])

        elif ch in ALPHA_SYMBOLS:
            result.append(ALPHA_SYMBOLS[ch])

    return " ".join(result)



# DECRYPT 2


def decrypt_alpha(text):

    tokens=text.split()

    reverse = {v:k for k,v in ARCADIA.items()}
    digit_rev = {v:k for k,v in ALPHA_DIGITS.items()}

    result=""

    for token in tokens:

        if token == "^2":
            result += " "
            continue

        if token in digit_rev:
            result += digit_rev[token]
            continue

        lower=False

        if token.endswith("^4"):
            token = token[:-2]
            lower=True

        if token.endswith("²"):
            token = token[:-1]

        if token in reverse:

            letter = reverse[token]

            if lower:
                letter = letter.lower()

            result += letter

    return result



# MENU


def main():

    while True:

        print("\n1 Encrypt")
        print("2 Decrypt")
        print("3 Exit")

        choice = input("> ")

        if choice == "1":

            print("1 BETA Mode")
            print("2 ALPHA Mode")

            mode = input("> ")

            message = input("Message: ")

            if mode == "1":
                print("\nEncrypted:\n")
                print(encrypt_beta(message))

            elif mode == "2":
                print("\nEncrypted:\n")
                print(encrypt_alpha(message))


        elif choice == "2":

            print("1 BETA Mode")
            print("2 ALPHA Mode")

            mode = input("> ")

            message = input("Encrypted text: ")

            if mode == "1":
                print("\nDecrypted:\n")
                print(decrypt_beta(message))

            elif mode == "2":
                print("\nDecrypted:\n")
                print(decrypt_alpha(message))


        elif choice == "3":
            break


if __name__ == "__main__":
    banner()
    main()