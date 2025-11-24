# ==============================================================
# TP Compte Bancaire – Version complète (tout-en-un)
# Conforme aux deux exercices + extensions
# ==============================================================

class CompteBancaire:
    """Représente un compte bancaire avec encapsulation du solde"""
    
    def __init__(self, titulaire: str = "", solde_initial: float = 0.0):
        self._titulaire = titulaire.strip().title()   # pour la version 1
        self._solde = float(solde_initial)
        self._historique = []                         # extension historique
        
        if self._solde < 0:
            self._solde = 0.0

    # --------------------- Propriétés ---------------------
    @property
    def titulaire(self) -> str:
        return self._titulaire

    @property
    def solde(self) -> float:
        return self._solde

    @solde.setter
    def solde(self, nouveau_solde: float):
        if nouveau_solde < 0:
            print("Erreur : solde ne peut pas être négatif.")
        else:
            self._solde = nouveau_solde

    # --------------------- Méthodes principales ---------------------
    def deposer(self, montant: float):
        if montant <= 0:
            print("Montant invalide (doit être > 0).")
            return
        self._solde += montant
        self._historique.append(f"+ {montant} €")
        print(f"{montant} € déposés. Nouveau solde : {self._solde:.2f} €")

    def retirer(self, montant: float):
        if montant <= 0:
            print("Montant invalide (doit être > 0).")
            return
        if montant > self._solde:
            print(f"Fonds insuffisants ! Solde actuel : {self._solde:.2f} €")
            return
        self._solde -= montant
        self._historique.append(f"- {montant} €")
        print(f"{montant} € retirés. Solde restant : {self._solde:.2f} €")

    def calculer_interet(self, taux_annuel: float = 2.0) -> float:
        """Extension : calcule les intérêts annuels"""
        interet = self._solde * (taux_annuel / 100)
        print(f"Intérêts annuels ({taux_annuel}%) : {interet:.2f} €")
        return interet

    def releve(self):
        """Extension : affiche l'historique des opérations"""
        print("\n=== Relevé d'opérations ===")
        if not self._historique:
            print("Aucune opération.")
        else:
            for op in self._historique:
                print(op)
        print(f"Solde actuel : {self._solde:.2f} €")
        print("==========================\n")

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self._solde:.2f} €"


# ==============================================================
# Version avec association : un Client possède un CompteBancaire
# ==============================================================

class Client:
    """Un client possède un ou plusieurs comptes (relation « a un »)"""
    
    def __init__(self, nom: str):
        self._nom = nom.strip().title()
        self._comptes = []                      # plusieurs comptes possibles

    def ajouter_compte(self, solde_initial: float = 0.0):
        compte = CompteBancaire(self._nom, solde_initial)  # titulaire = nom du client
        self._comptes.append(compte)
        print(f"Nouveau compte créé pour {self._nom} (solde initial : {solde_initial} €)")
        return compte

    @property
    def nom(self) -> str:
        return self._nom

    def afficher(self):
        print(f"Client : {self._nom}")
        if not self._comptes:
            print("   Aucun compte.")
        else:
            for i, c in enumerate(self._comptes, 1):
                print(f"   Compte {i} → {c}")

    # Méthodes de convenance (délégation)
    def deposer(self, montant: float, numero_compte: int = 0):
        if 0 <= numero_compte < len(self._comptes):
            self._comptes[numero_compte].deposer(montant)
        else:
            print("Numéro de compte invalide.")

    def retirer(self, montant: float, numero_compte: int = 0):
        if 0 <= numero_compte < len(self._comptes):
            self._comptes[numero_compte].retirer(montant)
        else:
            print("Numéro de compte invalide.")


# ==============================================================
# Tests / Démonstration (à décommenter selon l'exercice voulu)
# ==============================================================

if __name__ == "__main__":
    print("=== Version 1 : CompteBancaire seul ===\n")
    compte1 = CompteBancaire("Ali", 1000)
    compte1.deposer(500)
    compte1.retirer(200)
    compte1.retirer(2000)        # doit échouer
    compte1.calculer_interet(3)
    compte1.releve()

    print("\n=== Version 2 : Client + association ===\n")
    cli = Client("Yassir")
    cli.ajouter_compte(250.80)         # compte 0
    cli.ajouter_compte(1000)           # compte 1
    
    cli.deposer(150, 0)
    cli.retirer(50, 0)
    cli.retirer(2000, 0)               # fonds insuffisants
    cli.deposer(300, 1)
    
    cli.afficher()
    
    # Relevé du premier compte du client
    cli._comptes[0].releve()