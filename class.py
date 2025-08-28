# Parent Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self._storage = storage      # Encapsulation (protected attribute)
        self._battery = battery      # Encapsulation (protected attribute)

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self, amount):
        self._battery += amount
        if self._battery > 100:
            self._battery = 100
        print(f"{self.brand} {self.model} charged to {self._battery}% 🔋")

    def get_battery(self):
        return self._battery


# Child Class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # Inheritance
        self.cooling_system = cooling_system

    def play_game(self, game):
        if self._battery > 10:
            print(f"Playing {game} on {self.brand} {self.model} 🎮 (Cooling: {self.cooling_system})")
            self._battery -= 10
        else:
            print("Battery too low to play games! ⚠️")


# Testing the Classes
phone1 = Smartphone("Samsung", "Galaxy S25", 256, 80)
phone2 = GamingPhone("Asus", "ROG 10", 512, 60, "Liquid Cooling")

phone1.call("0712345678")
phone1.charge(30)

phone2.play_game("PUBG Mobile")
print("Battery left:", phone2.get_battery(), "%")
