
# Semi-Automated Weeder Cum Sprayer Bot
# Main control program

from mobility import (
    forward, reverse, turn_left,
    turn_right, stop
)
from weeding import start_weeding, stop_weeding
from spraying import start_spraying, stop_spraying

def main():

    print("SEMI-AUTOMATED WEEDER CUM SPRAYER BOT")

    while True:

        print("\n1. Forward")
        print("2. Reverse")
        print("3. Turn Left")
        print("4. Turn Right")
        print("5. Stop")
        print("6. Weeding ON")
        print("7. Weeding OFF")
        print("8. Spraying ON")
        print("9. Spraying OFF")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            forward()

        elif choice == "2":
            reverse()

        elif choice == "3":
            turn_left()

        elif choice == "4":
            turn_right()

        elif choice == "5":
            stop()

        elif choice == "6":
            start_weeding()

        elif choice == "7":
            stop_weeding()

        elif choice == "8":
            start_spraying()

        elif choice == "9":
            stop_spraying()

        elif choice == "0":
            stop()
            stop_weeding()
            stop_spraying()
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
