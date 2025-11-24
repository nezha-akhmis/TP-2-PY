# ========================
# Classe CompteBancaire (encapsulation du solde)
# ========================
class CompteBancaire:
    def __init__(self, solde_initial: float = 0.0):
        self._solde = float(solde_initial)      # attribut protégé

    # Getter pour le solde (lecture seule depuis l'extérieur)
    @property
    def solde(self) -> float:
        return self._solde

    def deposer(self, montant: float):
        if montant > 0:
            self._solde += montant
            print(f"{montant} € déposés.")
        else:
            print("Montant invalide.")

    def retirer(self, montant: float):
        if montant <= 0:
            print("Montant invalide.")
            return False
        if montant > self._solde:
            print("Solde insuffisant.")
            return False
        self._solde -= montant
        print(f"{montant} € retirés.")
        return True

    def __str__(self):
        return f"Solde : {self._solde:.2f} €"


# ========================
# Classe Client (possède un compte → association "a un")
# ========================
class Client:
    def __init__(self, nom: str):
        self._nom = nom.strip().title()
        # Un client possède un compte bancaire (composition / agrégation)
        self._compte = CompteBancaire()        # solde initial = 0 par défaut

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def compte(self):
        return self._compte

    def afficher(self):
        print(f"Client : {self._nom}, {self._compte}")

    # Méthodes de convenance qui délèguent au compte
    def deposer(self, montant: float):
        self._compte.deposer(montant)

    def retirer(self, montant: float):
        self._compte.retirer(montant)


# ========================
# Exemple d'utilisation (exactement comme dans la consigne)
# ========================
if __name__ == "__main__":
    cli = Client("Yassir")
    cli.deposer(250.80)
    cli.retirer(50)
    cli.afficher()