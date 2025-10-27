import random

MAX_LINES = 10
MAX_BET = 100000
MIN_BET = 10

ROWS = 5
COLS = 5

symbol_count = {
    "A": 8,
    "B": 10,
    "C": 8,
    "D": 6
}

symbol_value = {
    "A": 15,
    "B": 12,
    "C": 8,
    "D": 5
}

turn_counter = 0  # Tracks the number of spins


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winnings_lines = []
    consolation_prize = 0

    max_valid_lines = min(lines, ROWS)

    diagonals = [
        [columns[i][i] for i in range(min(ROWS, COLS))],
        [columns[i][COLS - i - 1] for i in range(min(ROWS, COLS))]
    ]

    for line in range(max_valid_lines):
        symbol = columns[0][line]
        matching_count = sum(1 for column in columns if column[line] == symbol)

        if matching_count == COLS:
            winnings += values[symbol] * bet
            winnings_lines.append(f"Row {line + 1}")
        elif matching_count >= COLS - 1:
            consolation_prize += values[symbol] * (bet // 4)

    for i, diag in enumerate(diagonals):
        if all(sym == diag[0] for sym in diag):
            winnings += values[diag[0]] * bet
            winnings_lines.append(f"Diagonal {i + 1}")
        elif sum(1 for sym in diag if sym == diag[0]) >= COLS - 1:
            consolation_prize += values[diag[0]] * (bet // 4)

    winnings += consolation_prize
    return winnings, winnings_lines


def get_slot_machine_spin(rows, cols, symbols, force_win=False):
    all_symbols = []
    for symbol, count in symbols.items():
        all_symbols.extend([symbol] * count)

    columns = []

    if force_win:
        # Force a win by making all columns the same in one row
        win_symbol = random.choice(list(symbols.keys()))
        for _ in range(cols):
            column = [win_symbol] * rows  # All same symbol in a row
            columns.append(column)
    else:
        for _ in range(cols):
            column = random.choices(all_symbols, k=rows)
            columns.append(column)

    return columns


def print_slot_machine(columns):
    print("\n🎰 Slot Machine 🎰\n")
    for row in range(len(columns[0])):
        print(" | ".join(column[row] for column in columns))
    print()


def deposit():
    while True:
        amount = input("What would you like to deposit? ₹")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")


def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")


def get_bet():
    while True:
        amount = input("What would you like to bet on each line? ₹")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                return amount
            print(f"Amount must be between ₹{MIN_BET} - ₹{MAX_BET}")
        else:
            print("Please enter a valid number.")


def spin(balance):
    global turn_counter
    turn_counter += 1  # Increase turn count

    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print(f"❌ You don't have enough to bet that amount. Your current balance is: ₹{balance}")
        else:
            break

    print(f"✅ You are betting ₹{bet} on {lines} lines. Total bet: ₹{total_bet}")

    # Force win on every 2nd and 4th turn
    force_win = turn_counter % 2 == 0 or turn_counter % 4 == 0
    slots = get_slot_machine_spin(ROWS, COLS, symbol_count, force_win=force_win)

    print_slot_machine(slots)

    winnings, winnings_lines = check_winnings(slots, lines, bet, symbol_value)

    if winnings > 0:
        print(f"🎉 You won ₹{winnings}!")
        if winnings_lines:
            print(f"✅ Winning Lines:", *winnings_lines)
    else:
        print("❌ No big win this time, but try again!")

    return winnings - total_bet


def main():
    balance = deposit()
    while True:
        print(f"\n💰 Current balance: ₹{balance}")
        answer = input("Press Enter to spin (q to quit): ")
        if answer.lower() == "q":
            break
        balance += spin(balance)

    print(f"\n🚀 You left with ₹{balance}. Thanks for playing! 🎰")


main()
