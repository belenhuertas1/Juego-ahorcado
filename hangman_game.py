import random
from PyMultiDictionary import MultiDictionary
dic = MultiDictionary( )

someWords = [
    "abjurar",
    "acallar",
    "acicatear",
    "acuñar",
    "aducir",
    "agazapar",
    "ahondar",
    "alardear",
    "albergar",
    "aliviar",
    "amedrentar",
    "amodorrar",
    "anidar",
    "apaciguar",
    "apear",
    "apercibir",
    "aprestar",
    "aprovechar",
    "jadear",
    "arrumbar",
    "asir",
    "atenazar",
    "atrincherar",
    "augurar",
    "avizorar",
    "azuzar",
    "balbucir",
    "bregar",
    "cejar",
    "columbrar",
    "desazonar",
    "desentrañar",
    "desistir",
    "desvanecer",
    "dirimir",
    "discernir",
    "encaramar",
    "encomendar",
    "enraizar",
    "esbozar",
    "escabullir",
    "escarbar",
    "estremecer",
    "explayar",
    "hurgar",
    "inmutar",
    "perorar",
    "pregonar",
    "rehuir",
    "resarcir",
    "solaz",
    "traslucir",
    "abuhardillado",
    "acróstico",
    "alfeizar",
    "abuhardillado",
    "acrostico",
    "alfeizar",
    "algarabia",
    "anfora",
    "antero",
    "apocrifo",
    "arcano",
    "aurora",
    "baladro",
    "bisoñez",
    "bucolico",
    "caligine",
    "cendal",
    "cienaga",
    "clepsidra",
    "crisol",
    "cuasar",
    "dedalo",
    "epifania",
    "fosfeno",
    "galbana",
    "hermetico",
    "ignifugo",
    "lugubre",
    "miasma"
]

word = random.choice(someWords)
meaning = dic.meaning("es" , word)

print("Adivina la palabra!!")
letterGuessed = ''
chances = 15
win = 0
len(word)
for _ in word:
    print('_', end=' ')
print()

try:
    while chances != 0 and win == 0:
        print(f"Te quedan {chances} intentos.")
        guess = input("Escribe una letra para adivinar: ")

        if not guess.isalpha():
            print("Escribe una LETRA")
            continue
        elif len(guess) > 1:
            print("Escribe una ÚNICA letra")
            continue
        elif guess in letterGuessed:
            print("Ya has adivinado esa letra")
            continue

        letterGuessed += guess

        if guess not in word:
            print("Tu letra no está en la palabra :(")
            chances -= 1
        else:
            print("¡Has acertado la letra!")

        for char in word:
            if char in letterGuessed:
                print(char, end=' ')
            else:
                print('_', end=' ')
        print()  

        if all(c in letterGuessed for c in word):
            print(f"La palabra era: {word}")
            print("¡Muy bien, has ganado!!")
            print(f"Definición: {meaning}")
            win = 1

    if chances == 0 and win == 0:
        print("Has perdido, inténtalo de nuevo :(")
        print(f"La palabra era: {word}")
        print(f"Definición:{meaning}")

except KeyboardInterrupt:
    print("Adiós, inténtalo de nuevo.")
    exit()