HISTORY_FILE = "history.txt"


def show_file():
    try:
        with open(HISTORY_FILE, 'r') as file:
            lines = file.readlines()

        if not lines:
            print("No history found!")
        else:
            for line in reversed(lines):
                print(line.strip())

    except FileNotFoundError:
        print("No history file found!")


def clear_history():
    open(HISTORY_FILE, 'w').close()
    print("History cleared.")


def save_file_history(expression, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(expression + " = " + str(result) + "\n")


def parse_input(user_input):
    for op in ["+", "-", "*", "/"]:
        if op in user_input:
            parts = user_input.split(op)
            if len(parts) == 2:
                return parts[0], op, parts[1]
    return None, None, None


def format_result(result):
    if result.is_integer():
        return int(result)
    else:
        return round(result, 4) 


def calculate(user_input):
    user_input = user_input.replace(" ", "")

    num1_str, op, num2_str = parse_input(user_input)

    if not op:
        print("Invalid input. Example: 8+8 or 8 / 8")
        return

    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
    except ValueError:
        print("Invalid numbers.")
        return

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Cannot divide by zero!")
            return
        result = num1 / num2

    result = format_result(result)

    print("Result:", result)
    save_file_history(user_input, result)


def main():
    print("____ SIMPLE CALCULATOR ____")
    print("Commands: history | clear | exit")

    while True:
        user_input = input("Enter calculation: ").strip()

        if user_input == "exit":
            print("Goodbye!")
            break
        elif user_input == "history":
            show_file()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)


main()
