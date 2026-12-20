"""Print one excuse for forgetting an important meeting.

The joke treats the reminder the way people treat software updates:
acknowledged, postponed, and then completely forgotten. It is meant
to sound like something an employee could actually say to a boss.
"""

EXCUSE = (
    "Sorry, my brain treated 'important meeting' like a software "
    "update and clicked 'remind me later.'"
)


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
