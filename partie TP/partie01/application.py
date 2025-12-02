from abc import ABC, abstractmethod

# Interface Compte
class Compte(ABC):
    @abstractmethod
    def stock(self):
        pass
    
    @abstractmethod
    def achat(self):
        pass
    
    @abstractmethod
    def commande(self):
        pass

# Implémentations concrètes des comptes
class Gestionnaire(Compte):
    def stock(self):
        print("Gestionnaire: Gestion complète du stock")
    
    def achat(self):
        print("Gestionnaire: Réalisation d'achats")
    
    def commande(self):
        print("Gestionnaire: Gestion des commandes")
    
    def voirRevenus(self):
        print("Gestionnaire: Consultation des revenus totaux")

class Vendeur(Compte):
    def stock(self):
        print("Vendeur: Consultation du stock")
    
    def achat(self):
        print("Vendeur: Réalisation d'achats")
    
    def commande(self):
        print("Vendeur: Prise de commandes")

class Visiteur(Compte):
    def stock(self):
        print("Visiteur: Consultation du stock disponible")
    
    def achat(self):
        print("Visiteur: Réalisation d'achats")
    
    def commande(self):
        print("Visiteur: Passage de commandes")

# Factory Interface
class CompteFactory(ABC):
    @abstractmethod
    def createCompte(self, type_compte):
        pass

# Factory Concrète
class ConcreteCompteFactory(CompteFactory):
    def createCompte(self, type_compte):
        type_compte = type_compte.lower()
        
        if type_compte == "gestionnaire":
            return Gestionnaire()
        elif type_compte == "vendeur":
            return Vendeur()
        elif type_compte == "visiteur":
            return Visiteur()
        else:
            raise ValueError(f"Type de compte inconnu: {type_compte}")

# Code client
if __name__ == "__main__":
    factory = ConcreteCompteFactory()
    
    print("=== Application de Gestion de Stock ===\n")
    
    # Création des différents types de comptes
    comptes = [
        factory.createCompte("gestionnaire"),
        factory.createCompte("vendeur"),
        factory.createCompte("visiteur")
    ]
    
    # Test des fonctionnalités pour chaque compte
    for i, compte in enumerate(comptes, 1):
        print(f"--- Compte {i}: {compte.__class__.__name__} ---")
        compte.stock()
        compte.achat()
        compte.commande()
        
        # Fonctionnalité spécifique au gestionnaire
        if isinstance(compte, Gestionnaire):
            compte.voirRevenus()
        
        print()