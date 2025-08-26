# Exercice Pokémon - Hamid Adjaho

class Pokemon:
    def __init__(self, nom, points_de_vie, attaque, defense):
        self.nom = nom
        self.points_de_vie = points_de_vie
        self.attaque = attaque
        self.defense = defense

    def est_vivant(self):
        return self.points_de_vie > 0

    def recevoir_degats(self, valeur):
        degats = max(0, valeur - self.defense)
        self.points_de_vie -= degats
        print(self.nom, "reçoit", degats, "dégâts. PV restants :", self.points_de_vie)
        if not self.est_vivant():
            print(self.nom, "est KO !")

    def attaquer(self, cible):
        print(self.nom, "attaque", cible.nom)
        degats = self.attaque
        degats = self.calcul_avantage(cible, degats)
        cible.recevoir_degats(degats)

    def calcul_avantage(self, cible, degats):
        return degats


class PokemonFeu(Pokemon):
    def calcul_avantage(self, cible, degats):
        if isinstance(cible, PokemonPlante):
            print("C'est super efficace !")
            return int(degats * 1.5)
        if isinstance(cible, PokemonEau):
            print("Ce n'est pas très efficace...")
            return int(degats * 0.5)
        return degats


class PokemonEau(Pokemon):
    def calcul_avantage(self, cible, degats):
        if isinstance(cible, PokemonFeu):
            print("C'est super efficace !")
            return int(degats * 1.5)
        if isinstance(cible, PokemonPlante):
            print("Ce n'est pas très efficace...")
            return int(degats * 0.5)
        return degats


class PokemonPlante(Pokemon):
    def calcul_avantage(self, cible, degats):
        if isinstance(cible, PokemonEau):
            print("C'est super efficace !")
            return int(degats * 1.5)
        if isinstance(cible, PokemonFeu):
            print("Ce n'est pas très efficace...")
            return int(degats * 0.5)
        return degats


# Combat principal
if __name__ == "__main__":
    pikachu = PokemonFeu("Pikachu", 50, 10, 5)
    bulbizarre = PokemonPlante("Bulbizarre", 60, 8, 6)

    print("Début du combat Pokémon")
    while pikachu.est_vivant() and bulbizarre.est_vivant():
        pikachu.attaquer(bulbizarre)
        if bulbizarre.est_vivant():
            bulbizarre.attaquer(pikachu)
        print("------------------------------")
    print("Fin du combat")
