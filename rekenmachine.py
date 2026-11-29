
# Schrijf een simpele rekenmachine. De gebruiker moet twee getallen en een operatie invoeren.
# Het programma moet de berekening uitvoeren en het resultaat printen.
def main():
    asking_for_input(0, 0,0)

def asking_for_input(first_number, operation, second_number):
    print("+------------------------------------------+")
    print("|                Calculator                |")
    print("+------------------------------------------+")
    print("Input your first number,")
    first_number = input(" > ")
    print("+------------------------------------------+")
    print("Input your operation,")
    operation = input("[+, -, *, /] > ")
    print("+------------------------------------------+")
    print("Input your second number,")
    second_number = input(" > ")
    return first_number, operation, second_number



main()

result = 0


# Voorbeeld:
# Enter the first number: 5.1
# Enter the second number: 3
# Enter the operation: +
# The result is: 8.1

# Het programma moet de volgende operaties ondersteunen: +, -, *, /
# Als de gebruiker een ongeldige operatie invoert, moet het programma "Invalid operation" printen.

