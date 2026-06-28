
class SuperHero:

    def __init__(self,name,power,universe):

        self.name = name
        self.power = power
        self.universe = universe

    def display_SuperHero(self):
        print(f"Name :{self.name}, Super power :{self.power}, Universe :{self.universe}")


hero_instance = SuperHero("Minnalmurali","run","basil")
hero_instance.display_SuperHero()
