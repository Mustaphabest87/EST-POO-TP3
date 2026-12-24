class Compte:
    def __init__(self, titulaire, solde_initial):
        self._titulaire = titulaire
        self._solde = solde_initial

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("montant invalide")
        self._solde = self._solde + montant

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("montant invalide")
        if montant > self._solde:
            raise ValueError("solde insuffisant")
        self._solde = self._solde - montant

    def __str__(self):
        return f"Compte ({self._titulaire}): {self._solde:.2f}"


c = Compte("Amina", 100.0)
c.deposer(50)
c.retirer(30)
print(c)

try:
    c.retirer(500)
except ValueError as e:
    print("Erreur:", e)

try:
    c.deposer(-5)
except ValueError as e:
    print("Erreur:", e)

print(c)
c._solde = -500
print(c)