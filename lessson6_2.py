try:
    print("Sart code...")
    print(error)
    print("no errors")
except:
    peint("theres an error")

print("code")

try:
    number = int("hallo")
except ValueError:
    print("error")

try:
    value = int("hallo")
    result = 1ß / 0
except ValueError:
    print("Fehler beim umwandeln")
except ZeroDivisionError:
    print("Fehler beim 10 / 0")

try:
    value = int(input("hallo"))
except (ValueError, TypeError):
    print("error")

try:
    nuber = int(input("hallo"))
except ValueError:
    print("error1")
else:
    print(f"das doppelte von {number} ist {number * 2}")

try:
    print("start")
    x = 1 / 0
except ZeroDivisionError:
    print("fehler wurde gefangen")
finally:
    print("dieser block läuft immer!")

print("\n\n\nkomplettes beispiel mit blöcke")
try:
    text = input("Gebe eine Zahl ein: ")
    number = int(text)
except ValueError:
    print("error")
else:
    print("Umwandung succes")
finally:
    print("try expect zeile beendet")
