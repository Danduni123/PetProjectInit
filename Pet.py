import tkinter as tk


pet_name = "Tim"
food = "Treat"
hp = 100
energy = 60
tiredness = 0
fun = 50
inventory = ["lettuce", "pellets", "treat"]


def update_labels():
    hp_label.config(text="HP: " + str(hp))
    energy_label.config(text="Energy: " + str(energy) + " / 100")
    tiredness_label.config(text="Tiredness: " + str(tiredness) + " / 100")
    fun_label.config(text="Fun: " + str(fun) + " / 100")
    inventory_label.config(text="Inventory: " + str(inventory))


def feed_pet():
    global hp
    hp = min(100, hp + 10)
    inventory.append(food)
    status_label.config(text=pet_name + " liked the treat!")
    update_labels()


def play_with_pet():
    global energy, tiredness, fun

    if energy < 15 or tiredness >= 100:
        status_label.config(text=pet_name + " is tired. Put him to sleep first.")
    else:
        energy = energy - 15
        tiredness = min(100, tiredness + 20)
        fun = min(100, fun + 15)
        status_label.config(text="You played with " + pet_name + ". He had fun!")

    update_labels()


def put_pet_to_sleep():
    global energy, tiredness
    energy = min(100, energy + 35)
    tiredness = max(0, tiredness - 35)
    status_label.config(text=pet_name + " had a nap and feels rested.")
    update_labels()


def lower_hp():
    global hp
    hp = max(0, hp - 1)
    update_labels()
    window.after(10000, lower_hp)


window = tk.Tk()
window.title("Tim")
window.geometry("360x420")

name_label = tk.Label(window, text="Pet: " + pet_name)
name_label.pack(pady=8)

food_label = tk.Label(window, text="Food: " + food)
food_label.pack(pady=5)

hp_label = tk.Label(window, text="HP: " + str(hp))
hp_label.pack(pady=5)

energy_label = tk.Label(window, text="Energy: " + str(energy) + " / 100")
energy_label.pack(pady=5)

tiredness_label = tk.Label(window, text="Tiredness: " + str(tiredness) + " / 100")
tiredness_label.pack(pady=5)

fun_label = tk.Label(window, text="Fun: " + str(fun) + " / 100")
fun_label.pack(pady=5)

status_label = tk.Label(window, text="", wraplength=320)
status_label.pack(pady=8)

feed_button = tk.Button(window, text="Feed Tim", command=feed_pet)
feed_button.pack(pady=5)

play_button = tk.Button(window, text="Play with Tim", command=play_with_pet)
play_button.pack(pady=5)

sleep_button = tk.Button(window, text="Put Tim to Sleep", command=put_pet_to_sleep)
sleep_button.pack(pady=5)

inventory_label = tk.Label(window, text="Inventory: " + str(inventory))
inventory_label.pack(pady=8)

window.after(10000, lower_hp)
window.mainloop()
