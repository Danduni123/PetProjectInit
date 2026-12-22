class Hero:
    def __init__(self, name, money, hp=100):
        self.name = name
        self.money = money
        self.hp = hp

    def potion(self):
        self.hp += 10

athena = Hero("Athena", 500)
athena.potion()
print(athena.hp)


class Calculator():
     def add(x,y):
           print(x + y)
           return x + y
     def add_many(list):
           print(sum(list))
           return sum(list)
     def subtract(list):
           return list

Calculator.add(5,6)

class Hero:
    def __init__(self, name, money, inventory=[], hp):
        self.name = name
        self.money = money
        self.inventory = inventory
        self.hp = 100
        self.attack = 15
    def buy(self, item):
        self.inventory.append(item)
        print(self.inventory)
    def potion(self):
         self.hp += 10
    def attack(self, goblin):
         goblin.HP -= self.attack
def create_hero(name, money, inventory):
     x = Hero(name, money, inventory)
     return x
Athena = Hero("Athena", 500, ["child", "child2"])
Athena.buy("another Child")
Leo = ("Leo", 0, ["Sword"])

print(Athena.inventory)