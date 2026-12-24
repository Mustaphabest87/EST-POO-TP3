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

    @classmethod
    def nombre_comptes(cls):
        return cls._prochain_numero - 1

    @classmethod
    def depuis_ligne_csv(cls, ligne):
        champs = ligne.split(";")
        if len(champs) != 2:
            raise ValueError("ligne mal formee : " + ligne)
        try:
            solde = float(champs[1])
        except ValueError:
            raise ValueError("solde non numerique : " + champs[1]) from None
        return cls(champs[0], solde)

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

    def copie_de_sauvegarde(self):
        import copy
        return copy.copy(self)  # nouvel objet, meme numero

    def __eq__(self, autre):
        return isinstance(autre, Compte) and self._numero == autre._numero

    def __hash__(self):
        return hash(self._numero)

    def __str__(self):
        return f"Compte {self._numero} ({self._titulaire}): {self._solde:.2f}"


def oui(b):
    return "oui" if b else "non"


a = Compte("Amina", 100.0)
b = a                        # alias: meme objet
c = Compte("Amina", 100.0)   # autre compte, meme titulaire
d = a.copie_de_sauvegarde()  # autre objet, meme numero
print(f"a/b: meme objet {oui(a is b)}, egaux {oui(a == b)}")
print(f"a/c: meme objet {oui(a is c)}, egaux {oui(a == c)}")
print(f"a/d: meme objet {oui(a is d)}, egaux {oui(a == d)}")
print(f"Ensemble {{a, b, c, d}}: {len({a, b, c, d})} comptes")
