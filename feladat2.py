szamok = []

for i in range(7):
    szam = int(input(f"{i+1}. szám: "))
    szamok.append(szam)

pozitiv = 0
negativ = 0
for sz in szamok:
    if sz > 0:
        pozitiv += 1
    elif sz < 0:
        negativ += 1

legnagyobb = max(szamok)
legkisebb = min(szamok)

print(f"Pozitív számok száma: {pozitiv}")
print(f"Negatív számok száma: {negativ}")
print(f"Legnagyobb szám: {legnagyobb}")
print(f"Legkisebb szám: {legkisebb}")