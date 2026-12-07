# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

import sys
import random

from game_utils import Player

from text import (
    GREETING_MESSAGE,
    GREETING_REPEAT,
    WIZARD_STATS_MESSAGE,
    WIZARD_CHOICE_MESSAGE,
    VALID_WIZARD_CHOICES,
    WIZARD_REPEAT_MESSAGE,
    WIZARD_REROLL_MESSAGE,
    WIZARD_GAME_OVER_MESSAGE,
)

from constants import (
    STARTING_MONEY_LOW,
    STARTING_MONEY_HIGH,
    STARTING_HEALTH_LOW,
    STARTING_HEALTH_HIGH,
    STARTING_MIN_DMG_LOW,
    STARTING_MIN_DMG_HIGH,
    STARTING_MAX_DMG_LOW,
    STARTING_MAX_DMG_HIGH,
)


def check_name_validity(player_name: str) -> bool:
    """
    Check whether the player's name is valid.

    A valid player name must contain only letters.

    Args:
        player_name: The name entered by the player.

    Returns:
        True if the name contains only letters.
        False otherwise.
    """

    # HINT:
    # Remember the string method:
    # my_string.isalpha()

    return player_name.isalpha()


def randomize_stats() -> dict[str, int]:
    """
    Generate random starting statistics for the player.

    The player's starting money, health, minimum damage,
    and maximum damage should each be generated using the
    corresponding constants imported from constants.py.

    Returns:
        A dictionary containing the following keys:
        - "money"
        - "health"
        - "min_damage"
        - "max_damage"

        Each key should store its randomly generated integer value.
    """

    # HINT:
    # Use random.randint(low, high)
    # and the constants imported above.

    starting_money = random.randint(STARTING_MONEY_LOW, STARTING_MONEY_HIGH)
    starting_health = random.randint(STARTING_HEALTH_LOW, STARTING_HEALTH_HIGH)
    starting_min_dmg = random.randint(STARTING_MIN_DMG_LOW, STARTING_MIN_DMG_HIGH)
    starting_max_dmg = random.randint(STARTING_MAX_DMG_LOW, STARTING_MAX_DMG_HIGH)

    # Return a dictionary containing the four values above.
    return {
        "money": starting_money,
        "health": starting_health,
        "min_damage": starting_min_dmg,
        "max_damage": starting_max_dmg,
    }


def display_stats(stats: dict[str, int]):
    """
    Display the player's current randomly generated statistics.

    The function should display:
    - starting money
    - starting health
    - minimum damage
    - maximum damage

    Args:
        stats: A dictionary containing the player's generated
               starting statistics.
    """

    # HINT:
    # "Display" means print.
    #
    # Dictionary values can be accessed like:
    # stats["money"]

    print("\nThe old man reveals the power of your blessing:")

    print(f"Money: {stats['money']}")
    print(f"Health: {stats['health']}")
    print(f"Min Damage: {stats['min_damage']}")
    print(f"Max Damage: {stats['max_damage']}")
def wizard_reroll(player_name: str) -> dict[str, int]:
    """
    Allow the player to accept or reroll their starting statistics.

    The player starts with one remaining letter per character
    in their name. Each reroll request consumes one letter.
    The player's actual name remains unchanged.

    Example: "Sam" allows two successful rerolls.
    Requesting a third reroll ends the game.

    The function should:
    1. Generate and display random starting statistics.
    2. Ask whether the player wants to keep or reroll them.
    3. Keep asking until a valid choice is entered.
       Invalid choices do not consume letters or regenerate stats.
    4. Return the current statistics if the player chooses "1".
    5. If the player chooses "2", subtract one remaining letter.
    6. If no letters remain, display the game-over message,
       pause for Enter, and end the program.
    7. Otherwise, generate new statistics and repeat.

    Args:
        player_name: The player's validated name.

    Returns:
        A dictionary containing the accepted starting statistics.
    """
    # The player begins with one letter for each character
    # in their name.
       # The player begins with one letter for each character
    # in their name.
    letters_remaining = len(player_name)

        # Introduce the blessing and curse system.
    print("\nOld Man: I can bestow a blessing upon you")
    print("to awaken your hidden potential.")
    print("But be warned, traveler.")
    print("Those who seek too much power may find themselves cursed instead.")

    # Generate the first set of stats.
    stats = randomize_stats()

    # Keep going until the player accepts their stats
    # or runs out of letters.
    while True:

        # Display the current stats.
        display_stats(stats)

        print(f"\nBlessings remaining: {letters_remaining}")

        # Ask the player whether to accept or receive another blessing.
        print('\nEnter "1" to accept your current blessing.')
        print('Enter "2" to receive another blessing.')

        choice = input("Your choice: ")

        # Validate the player's choice.
        while choice not in VALID_WIZARD_CHOICES:
            choice = input('Please enter "1" or "2": ')
        # Choice "1" means keep the current stats.
        if choice == "1":
            return stats

            # Warn the player before their final blessing.
        if letters_remaining == 1:
            print("\nOld Man: I must warn you, traveler.")
            print("Another blessing may come at a terrible cost.")
            print("Are you certain?")

            confirm = input('Enter "1" to stop or "2" to continue: ')

            while confirm not in VALID_WIZARD_CHOICES:
                confirm = input('Please enter "1" or "2": ')

            if confirm == "1":
                return stats

        # Consume one remaining blessing.
        letters_remaining -= 1

        # If no blessings remain, the curse activates.
        if letters_remaining <= 0:
            print("\nThe blessing turns into a curse.")
            print("A dark energy consumes your body as your strength fades.")
            print("Your journey ends before it could truly begin.")
            print("\nGAME OVER")

            input("Press Enter to exit...")
            sys.exit()

        # Generate new stats through another blessing.
        print("\nThe old man bestows another blessing upon you.")
        stats = randomize_stats()

def initialize_player() -> Player:
    """
    Create and return the player's Player object.

    The function should:
    1. Ask the player to enter a name.
    2. Validate the name using check_name_validity().
    3. Continue asking until a valid name is entered.
    4. Allow the player to generate and reroll starting statistics
       using wizard_reroll().
    5. Create a Player object using the player's name and accepted
       starting statistics.
    6. Return the completed Player object.

    Returns:
        A Player object containing the player's name and
        starting statistics.
    """

    # Ask for the player's name.
       # Introduce the traveler to Duskhaven.
    print("\nAs night falls, the forest grows dimmer.")
    print("Having lost your way, you wander through the darkness")
    print("until you notice a faint light growing closer.")
    print("As you approach, an elderly man greets you.")

    print("\nOld Man: Good evening, traveler.")
    print("It's dangerous to wander these woods alone after nightfall.")
    print("Come, you can rest here in our village.")

    print("\nOld Man: Before we go any further, may I ask your name?")

    player_name = input("\nEnter your name: ")


    # Check whether the name is valid.
    is_name_valid = check_name_validity(player_name)

    # Keep asking until a valid name is entered.
    while not is_name_valid:
        player_name = input(GREETING_REPEAT)
        is_name_valid = check_name_validity(player_name)

            # Welcome the player to the village.
    print(f"\nOld Man: Ahh, welcome to the village of Duskhaven, {player_name}.")

    # Generate and accept the player's starting stats.
    stats = wizard_reroll(player_name)

    # Create the Player object.
    #
    # HINT:
    # Create the Player object using the accepted stats.
    # Use stats["health"] as the player's max_health.
    # Player automatically initializes current health to max_health.
    player = Player(
        name=player_name,
        money=stats["money"],
        max_health=stats["health"],
        min_damage=stats["min_damage"],
        max_damage=stats["max_damage"],

        
    )

        # Randomly assign the player a class.
    player_classes = ["Mage", "Fighter", "Swordsman", "Archer"]
    player.player_class = random.choice(player_classes)

    # Display the player's assigned class.
    print(f"\nOld Man: And I see you're a {player.player_class}.")
    print("We don't get many of your kind around here.")

    return player