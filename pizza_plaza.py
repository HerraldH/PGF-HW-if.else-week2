# Je werkt in een pizzaria, en je moet een programma schrijven dat de kosten van een pizza berekent.
# Er zijn 3 maten pizza's Small (s), Medium (m) en Large (l).
# Een kleine pizza kost $15, een medium pizza kost $20 en een grote pizza kost $25.
# Als de klant extra pepperoni wil, kost dit $2 voor een kleine pizza en $3 voor een medium of grote pizza.
# Als de klant extra kaas wilt, dan kost dit $1.
# Pizza Plaza: price calculator

width = 54  # number of dashes between the + signs
price_width = 10
item_width = width - price_width - 2  # the 2 is the space on each side of the row

# (name, pizza price, extra pepperoni price)
sizes = {
    "s": ("Small", 15, 2),
    "m": ("Medium", 20, 3),
    "l": ("Large", 25, 3),
}
cheese_price = 1


def print_header(title):
    print("+" + "-" * width + "+")
    print(f"|{title:^{width}}|")
    print("+" + "-" * width + "+")


def print_row(item, price):
    price_text = f"€{price:.2f}"
    print(f"| {item:<{item_width}}{price_text:>{price_width}} |")


def ask_yes_no(question):
    while True:
        answer = input(f"{question} [y/n]: ").lower().strip()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please enter y or n.")


# --- Show the menu ---
print()
print("Welcome to pizzeria: Pizza Plaza!")

print_header("Pizza Menu")
for size, pizza_price, pepperoni_price in sizes.values():
    print_row(f"{size} Pepperoni Pizza", pizza_price)

print_header("Addons")
print_row("Extra Pepperoni (small pizza)", sizes["s"][2])
print_row("Extra Pepperoni (medium or large pizza)", sizes["m"][2])
print_row("Extra Cheese", cheese_price)
print("+" + "-" * width + "+")
print()

# --- Take the order ---
while True:
    print("We only offer Pepperoni Pizza's.")
    size = input("Which size would you like? [s/m/l]: ").lower().strip()
    if size in sizes:
        break
    print("Please enter s, m or l.")

size_name, pizza_price, pepperoni_price = sizes[size]

extra_pepperoni = ask_yes_no("Extra pepperoni?")
extra_cheese = ask_yes_no("Extra cheese?")

# --- Calculate the total ---
total = pizza_price
if extra_pepperoni:
    total += pepperoni_price
if extra_cheese:
    total += cheese_price

# --- Print the receipt ---
print()
print_header("Your order")
print_row(f"{size_name} pizza", pizza_price)
if extra_pepperoni:
    print_row("Extra pepperoni", pepperoni_price)
if extra_cheese:
    print_row("Extra cheese", cheese_price)
print("+" + "-" * width + "+")
print_row("Total", total)
print("+" + "-" * width + "+")

# Draw a Pizza using Turtle Graphics!

import turtle

BACKGROUND_COLOR = "#9EC388"
CRUST_COLOR = "#ECA84F"
SAUCE_COLOR = "#AD0509"
CHEESE_COLOR = "#FBC70F"

PEPPERONI_LOCATIONS = [
    [-70, 105],
    [-85, 175],
    [-25, 50],
    [-15, 100],
    [-25, 150],
    [-30, 205],
    [15, 50],
    [20, 120],
    [20, 200],
    [60, 156],
    [71, 215],
    [80, 90],
    [95, 150]
]

screen = turtle.Screen()
screen.bgcolor(BACKGROUND_COLOR)
screen.title("The pizza's all yours!")

my_turtle = turtle.Turtle()
my_turtle.pensize(5)
my_turtle.shape("circle")


def draw_circle(radius, line_color, fill_color):
    my_turtle.color(line_color)
    my_turtle.fillcolor(fill_color)
    my_turtle.begin_fill()
    my_turtle.circle(radius)
    my_turtle.end_fill()


def move_turtle(x, y):
    my_turtle.up()  # can also be written as my_turtle.penup()
    my_turtle.goto(x, y)
    my_turtle.down()


draw_circle(150, CRUST_COLOR, CRUST_COLOR)
move_turtle(0, 25)  # move a bit up
draw_circle(125, SAUCE_COLOR, CHEESE_COLOR)

for locations in PEPPERONI_LOCATIONS:
    move_turtle(locations[0], locations[1])
    draw_circle(10, SAUCE_COLOR, SAUCE_COLOR)

move_turtle(0, 150)  # Move to the center of circle
my_turtle.color(BACKGROUND_COLOR)

for x in range(0, 8):
    my_turtle.pendown()
    my_turtle.left(45)
    my_turtle.forward(150)
    my_turtle.penup()
    my_turtle.backward(150)

turtle.done()
















