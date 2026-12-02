# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from game_utils import Player
from text import (
    STORE_MESSAGE,
    VALID_STORE_CHOICES,
    STORE_REPEAT_MESSAGE,
)
from constants import (
    ROCK_PRICE,
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_PRICE,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_PRICE,
    SCISSORS_MAX_DAMAGE_BONUS,
    CROWN_PRICE,
)


def shop(player: Player):
   

    still_shopping = True

    while still_shopping:

        # Ask the player what they would like to buy.
        print(STORE_MESSAGE)
        player_store_choice = input("What would you like to buy? ")

        # Validate the player's choice.
        while player_store_choice not in VALID_STORE_CHOICES:
            print(STORE_REPEAT_MESSAGE)
            player_store_choice = input("What would you like to buy? ")

        # ----------------------------------------------------
        # CHOICE 1: WEIGHTED ROCK
        # ----------------------------------------------------
        if player_store_choice == "1":

            if player.has_weighted_rock:
                print("You already own a Weighted Rock!")

            elif player.money >= ROCK_PRICE:

                player.money -= ROCK_PRICE
                player.has_weighted_rock = True
                player.min_damage += ROCK_MIN_DAMAGE_BONUS

                print("You bought a Weighted Rock!")

                print(
                    f"Your minimum damage has increased to "
                    f"{player.min_damage}."
                )
            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 2: PAPER ARMOR
        # ----------------------------------------------------
        elif player_store_choice == "2":

            if player.has_paper_armor:
                print("You already own Paper Armor!")

            elif player.money >= PAPER_PRICE:
                # Pay for the item.
                player.money -= PAPER_PRICE
                # Mark the item as owned.
                player.has_paper_armor = True
                # Apply the maximum-health bonus.
                player.max_health += PAPER_MAX_HEALTH_BONUS

                
                print("You bought Paper Armor!")
                print(
                    f"Your max health has increased to "
                    f"{player.max_health}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 3: SHARPENED SCISSORS
        # ----------------------------------------------------
        elif player_store_choice == "3":

            if player.has_sharpened_scissors:
                print("You already own Sharpened Scissors!")

            elif player.money >= SCISSORS_PRICE:
                player.money -= SCISSORS_PRICE
                player.has_sharpened_scissors = True
                player.max_damage += SCISSORS_MAX_DAMAGE_BONUS


                print("You bought Sharpened Scissors!")
                print(
                    f"Your maximum damage has increased to "
                    f"{player.max_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 4: CROWN OF THE THREE HANDS
        # ----------------------------------------------------
        elif player_store_choice == "4":

            # Check whether the player already owns the crown.
            if player.has_crown:
                print("You already have the Crown of the Three Hands!")

            # Otherwise, check whether the player can afford it.
            elif player.money >= CROWN_PRICE:

                # Pay for the crown.
                player.money -= CROWN_PRICE

                # The crown is the game's win condition.
                player.has_crown = True

                print("You bought the Crown of the Three Hands!")
                print(
                    "You now possess the legendary prize of "
                    "Rock, Paper, Scissors!"
                )

                # Leave the store immediately after purchasing it.
                # We do this because it is the win condition of our game.
                still_shopping = False

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 5: LEAVE
        # ----------------------------------------------------
        elif player_store_choice == "5":
            print("You leave the shop.")
            still_shopping = False

        # Pause only if the player is staying in the store.
        if still_shopping:
            input("Press Enter to continue...")
