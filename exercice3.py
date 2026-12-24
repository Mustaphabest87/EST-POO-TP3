class Compte:
    _prochain_numero = 1  # attribut de classe partage

    def __init__(self, titulaire, solde_initial):
        if titulaire.strip() == "":
            raise ValueError("titulaire vide")
        if solde_initial < 0:
            raise ValueError("solde initial negatif")
        self._numero = Compte._prochain_numero
        Compte._prochain_numero += 1
        self._titulaire = titulaire  # "_": usage interne
        self._solde = solde_initial

    @property
    def numero(self):
        return self._numero

    @property
    def titulaire(self):
        return self._titulaire

    @property
    def solde(self):
        return self._solde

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


c = Compte("Amina", 100.0)
c.deposer(20)
print("Numero:", c.numero)
print("Titulaire:", c.titulaire)
print(f"Solde: {c.solde:.2f}")