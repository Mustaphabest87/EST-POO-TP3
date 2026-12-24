class Compte:
    _prochain_numero = 1  # attribut de classe partage

    def __init__(self, titulaire, solde_initial):
        self._numero = Compte._prochain_numero
        Compte._prochain_numero += 1
        if titulaire.strip() == "":
            raise ValueError("titulaire vide")
        if solde_initial < 0:
            raise ValueError("solde initial negatif")
        # self._numero = Compte._prochain_numero
        # Compte._prochain_numero += 1
        self._titulaire = titulaire  # "_": usage interne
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
        return f"Compte {self._numero} ({self._titulaire}): {self._solde:.2f}"


a = Compte("Amina", 100.0)
try:
    Compte("   ", 50.0)
except ValueError as e:
    print("Erreur:", e)
try:
    Compte("Karim", -10.0)
except ValueError as e:
    print("Erreur:", e)
b = Compte("Youssef", 250.0)
print(a)
print(b)