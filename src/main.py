from dfa_file import read_dfa
from counting import count_mistakes
import os


def read_n():
    # keep asking until user enters whole number 1-300
    while True:
        s = input("Enter N(0-300): ")
        if s.isdigit() and 0 <= int(s) <= 300:
            return int(s)
        print("Invalid input. Please enter a number between 0 and 300.")


def main():
    while True:
        print()
        print("1) Error % of a DFA on L (0...N))")
        print("2) Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            filename = input("DFA file: ").strip()
            if not os.path.isfile(filename):
                print("File not found.")
                continue
            delta, accepting, start = read_dfa(filename)
            n = read_n()
            mistakes, total = count_mistakes(delta, accepting, start, n)
            print(f"Mistakes: {mistakes} out of {total} strings")
            print(f"Error percentage: {mistakes * 100 / total:.6f}%")
        elif choice == "2":
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()