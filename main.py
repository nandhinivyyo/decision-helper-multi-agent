from agents import run_decision_helper


def main():

    print("\n====================================")
    print("       DECISION HELPER AI")
    print("====================================")

    print("\nWelcome! Let's solve your decision.")

    decision = input(
        "\nWhat decision are you struggling with?\n> "
    ).strip()

    if not decision:
        print("\nPlease enter a valid decision.")
        return

    print("\nStarting Multi-Agent Discussion...")

    try:
        run_decision_helper(decision)

    except Exception as error:
        print("\nApplication Error:", error)


if __name__ == "__main__":
    main()