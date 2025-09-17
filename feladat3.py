class SzamStatisztika:
    def init(self, szamok):
        self.szamok = szamok

    def legnagyobb(self):
        return max(self.szamok)

    def legkisebb(self):
        return min(self.szamok)

    def median(self):
        rendezett = sorted(self.szamok)
        n = len(rendezett)
        if n % 2 == 1:
            return rendezett[n // 2]
        else:
            return (rendezett[n // 2 - 1] + rendezett[n // 2]) / 2

    def paros_paratlan_szamolas(self):
        paros = 0
        paratlan = 0
        for sz in self.szamok:
            if sz % 2 == 0:
                paros += 1
            else:
                paratlan += 1
        return paros, paratlan

szamok = []
for i in range(7):
    szam = int(input(f"{i+1}. szám: "))
    szamok.append(szam)

stat = SzamStatisztika(szamok)

print("\n--- Statisztika ---")
print(f"Legnagyobb szám: {stat.legnagyobb()}")
print(f"Legkisebb szám: {stat.legkisebb()}")
print(f"Medián: {stat.median()}")
paros, paratlan = stat.paros_paratlan_szamolas()
print(f"Páros számok: {paros}")