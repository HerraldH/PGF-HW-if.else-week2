
# Schrijf een simpele rekenmachine. De gebruiker moet twee getallen en een operatie invoeren.
# Het programma moet de berekening uitvoeren en het resultaat printen.
def main():
    first_number, operation, second_number = asking_for_input()
    result = making_calculation(first_number, operation, second_number)
    print(f"The result is: {result}")


def asking_for_input():
    print("+------------------------------------------+")
    print("|                Calculator                |")
    print("+------------------------------------------+")
    print("Input your first number,")
    first_number = float(input(" > "))
    print("+------------------------------------------+")
    print("Input your operation,")
    operation = input("[+, -, *, /] > ")
    print("+------------------------------------------+")
    print("Input your second number,")
    second_number = float(input(" > "))
    return first_number, operation, second_number


def making_calculation(first_number, operation, second_number):
    if operation == "+":
        return first_number + second_number
    elif operation == "-":
        return first_number - second_number
    elif operation == "*":
        return first_number * second_number
    elif operation == "/":
        return first_number / second_number
    else:
        return "Invalid operation"


main()
# Voorbeeld:
# Enter the first number: 5.1
# Enter the second number: 3
# Enter the operation: +
# The result is: 8.1

# Het programma moet de volgende operaties ondersteunen: +, -, *, /
# Als de gebruiker een ongeldige operatie invoert, moet het programma "Invalid operation" printen.

