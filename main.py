import random
from Ordlista import ordlista

print("Välkommen till ordgissningsspelett!")

ord = ordlista

hemligt_ord = random.choice(ord)

gissade_bokstaver = []
forsok = 0

print("Jag tänker på ett ord med 9 bokstäver.")
print("Du ska gissa en bokstav i taget.")

while True:

    ordet = ""

    for bokstav in hemligt_ord:
        if bokstav in gissade_bokstaver:
            ordet = ordet + bokstav
        else:
            ordet = ordet + "_"

    print("Ordet är:", ordet)

    if ordet == hemligt_ord:
        print("Grattis! Du gissade hela ordet!")
        print("Du klarade det på", forsok, "försök!")
        break

    gissning = input("Gissa en bokstav: ")
    gissning = gissning.lower()

    gissade_bokstaver.append(gissning)

    forsok = forsok + 1

    if gissning in hemligt_ord:
        print("Rätt bokstav!")
    else:
        print("Fel bokstav!")

print("Tack för att du spelade!")