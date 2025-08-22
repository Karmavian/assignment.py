
class Superhero:
    def _init_(self, name, power, city):
        self.name = name        
        self.power = power      
        self.city = city       

    def introduce(self):
        print(f"I am {self.name}, I protect {self.city} with my {self.power}!")

    def fight(self, villain):
        print(f"{self.name} is fighting {villain} using {self.power}!")

class FlyingHero(Superhero):
    def _init_(self, name, power, city, flight_speed):
        super()._init_(name, power, city)
        self.flight_speed = flight_speed

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h!")

hero1 = Superhero("ThunderMan", "Lightning", "Metropolis")
hero2 = FlyingHero("SkyQueen", "Wind Control", "Cloud City", 500)


hero1.introduce()
hero1.fight("Dark Shadow")

hero2.introduce()
hero2.fly()