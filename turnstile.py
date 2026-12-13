
# CS 3110 - Formal Languages and Automata
# Turnstile Entry System with Emergency Trigger
#
# Group Members:
# Jacob Lee
# Justin Li
# Cecilia Nguyen
# Hope Gomez

import json
from pathlib import Path

# Load the DFA model from the JSON file
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "model" / "dfa.json"
)

with MODEL_PATH.open(encoding="utf-8") as file:
    MODEL = json.load(file)

STATES = tuple(MODEL["states"])
INPUTS = tuple(MODEL["alphabet"])
START_STATE = MODEL["start"]
ACCEPTING_STATES = set(MODEL["accepting"])
TRANSITIONS = MODEL["transitions"]


# Manage the current state of the turnstile
class Turnstile:

    def __init__(self):
        self.state = START_STATE

    # Process an input and update the state
    def handle(self, event):

        if event not in INPUTS:
            raise ValueError(
                "Invalid input: " + str(event)
            )

        previous = self.state
        self.state = TRANSITIONS[previous][event]

        return previous, self.state


# Command-line simulation
def main():

    machine = Turnstile()

    print("Turnstile Entry System")
    print("CS 3110 Group Project")

    while True:

        print("\nCurrent State:", machine.state)
        print(
            "Accepting State:",
            machine.state in ACCEPTING_STATES
        )

        print("\nSelect an action:")

        for i, event in enumerate(INPUTS, start=1):
            print(f"{i}. {event}")

        print("0. Exit")

        choice = input(
            "\nEnter choice: "
        ).strip()

        if choice == "0":
            print("Exiting system.")
            break

        # Reject invalid menu choices
        if not choice.isdigit():
            print("Invalid input. Enter a number.")
            continue

        choice = int(choice)

        if choice < 1 or choice > len(INPUTS):
            print("Invalid selection.")
            continue

        event = INPUTS[choice - 1]

        # Execute the DFA transition
        previous, current = machine.handle(event)

        print("\nTransition:")
        print(previous, "-->", current)

        if current == "Alarm":
            print("ALARM! Unauthorized entry attempted.")

        elif current == "Emergency_Unlocked":
            print("EMERGENCY! Turnstile unlocked.")

        elif current == "Entry_Granted":
            print("Entry granted successfully.")

        elif current == "Unlocked":
            print("Turnstile unlocked.")

        elif current == "Locked":
            print("Turnstile is locked.")


if __name__ == "__main__":
    main()

