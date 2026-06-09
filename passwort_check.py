#braucht mindestens ein großbuchstaben
#braucht mindestens eine zahl
#muss mindestens 8 buchstaben sein


def digit_check(passwort):
    for char in passwort:
        if char.isdigit():
            print("passwort enthält eine zahl")
            return True
    print("dein passwort hat keine zahl")
    return False

def upper_check(passwort):

    for char in passwort:
        if char.isupper():
            print("passwort enthält einen großbuchstaben ")
            return True
    print("dein passwort hat keinen großbuchstaben")
    return False

def anzahl_check(passwort):

        if len(passwort) >= 8:
            print("dein passwort ist lang genug")
            return True
        else:
            print("dein passwort ist zu kurz")
            return False


def passwort():
    gross_buchstabe = bool

    passwort_falsch = True

    while passwort_falsch:
        print("das passwort braucht ein buchstaben eine zahl und muss mindestens 8 zeichen lang sein")

        passwort = input("geben sie hier bitte das Passwort ein: ")

        print(" ")



        has_digit = digit_check(passwort)
        has_upper = upper_check(passwort)
        has_anzahl = anzahl_check(passwort)

        print(" ")
        if has_digit and has_upper and has_anzahl:
            print("dein passwort ist PERFEKT")
            break
        else:
            print("dein passwort funktioniert nicht")
            print("")
            continue



passwort()