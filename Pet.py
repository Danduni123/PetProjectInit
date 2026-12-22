class Turtle:
    def __init__(self, name, food, hp=100):
        self.name = name
        self.food = food
        self.hp = hp

    def potion(self):
        self.hp += 10

feed_tim = Turtle("Feed Tim", "Treat")
feed_tim.potion()
print(feed_tim.hp)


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

class TurtlePet:
    def __init__(self, name, food, inventory=[], hp=100):
        self.name = name
        self.food = food
        self.inventory = inventory
        self.hp = hp
        self.attack = 15
    def buy(self, item):
        self.inventory.append(item)
        print(self.inventory)
    def potion(self):
         self.hp += 10
    def attack(self, goblin):
         goblin.HP -= self.attack
def create_turtle(name, food, inventory):
     x = TurtlePet(name, food, inventory)
     return x
FeedTim = TurtlePet("Feed Tim", "Treat", ["lettuce", "pellets"])
FeedTim.buy("treat")
Leo = ("Leo", "Treat", ["lettuce"])

print(FeedTim.inventory)

import tkinter as tk

window = tk.Tk()
window.title("Feed Tim")
window.geometry("300x250")

name_label = tk.Label(window, text="Pet: " + FeedTim.name)
name_label.pack(pady=10)

food_label = tk.Label(window, text="Food: " + FeedTim.food)
food_label.pack(pady=10)

hp_label = tk.Label(window, text="HP: " + str(FeedTim.hp))
hp_label.pack(pady=10)

def feed_pet():
    FeedTim.potion()
    hp_label.config(text="HP: " + str(FeedTim.hp))
    FeedTim.inventory.append(FeedTim.food)
    inventory_label.config(text="Inventory: " + str(FeedTim.inventory))

feed_button = tk.Button(window, text="Feed Tim", command=feed_pet)
feed_button.pack(pady=10)

inventory_label = tk.Label(window, text="Inventory: " + str(FeedTim.inventory))
inventory_label.pack(pady=10)

window.mainloop()