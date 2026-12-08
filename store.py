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
   
        # Update the displayed store item names.
    store_message = STORE_MESSAGE.replace(
        "Weighted Rock", "Serum of Strength"
    ).replace(
        "Paper Armor", "Elixir of Life"
    ).replace(
        "Sharpened Scissors", "Potion of Might"
    ).replace(        "Rock, Paper, Scissors Emporium", "Duskhaven Emporium"    )
    
    # Update the item names in the invalid-choice menu.
    store_repeat_message = STORE_REPEAT_MESSAGE.replace(
        "Weighted Rock", "Serum of Strength"
    ).replace(
        "Paper Armor", "Elixir of Life"
    ).replace(
        "Sharpened Scissors", "Potion of Might"
    )
        
    still_shopping = True

    while still_shopping:


        # Display the player's current information.
        print(f"\nName:       {player.name}")
        print(f"Class:      {player.player_class}")
        print(f"Money:      {player.money}")
        print(f"Health:     {player.health}/{player.max_health}")
        print(f"Min Damage: {player.min_damage}")
        print(f"Max Damage: {player.max_damage}")
    
        # Ask the player what they would like to buy.
        print(store_message)
        player_store_choice = input("What would you like to buy? ")

        # Validate the player's choice.
        while player_store_choice not in VALID_STORE_CHOICES:
            print(store_repeat_message)
            player_store_choice = input("What would you like to buy? ")

        # ----------------------------------------------------
        # CHOICE 1: WEIGHTED ROCK
        # ----------------------------------------------------
        if player_store_choice == "1":

            if player.has_weighted_rock:
                print("You already own a Serum of Strength!")

            elif player.money >= ROCK_PRICE:

                player.money -= ROCK_PRICE
                player.has_weighted_rock = True
                player.min_damage += ROCK_MIN_DAMAGE_BONUS

                print("You bought a Serum of Strength!")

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
                print("You already own the Elixer of Life!")

            elif player.money >= PAPER_PRICE:
                # Pay for the item.
                player.money -= PAPER_PRICE
                # Mark the item as owned.
                player.has_paper_armor = True
                # Apply the maximum-health bonus.
                player.max_health += PAPER_MAX_HEALTH_BONUS

                
                print("You bought the Elixer of Life!")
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
                print("You already own a Potion of Might!")

            elif player.money >= SCISSORS_PRICE:
                player.money -= SCISSORS_PRICE
                player.has_sharpened_scissors = True
                player.max_damage += SCISSORS_MAX_DAMAGE_BONUS


                print("You bought a Potion of Might!")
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

            # Check whether the player can afford the crown.
            elif player.money >= CROWN_PRICE:

                # Pay for the crown.
                player.money -= CROWN_PRICE

                # The crown is the game's win condition.
                player.has_crown = True

                print("\nYou bought the Crown of the Three Hands!")

                # Display the alternate victory dialogue.
                print("\nMerchant:")
                print("Ahh, the Crown of the Three Hands.")
                print("It was discovered deep within the forest many years ago.")
                print("Not much is known about its origins.")

                input("\nPress Enter to continue...")

                print("\nAs the merchant places the crown into your hands,")
                print("it begins to radiate a mysterious golden light.")
    
                print("\nThe ground trembles beneath your feet as the")
                print("darkness surrounding Duskhaven begins to fade.")
    
                print("\nFaint screams echo from deep within the forest")
                print("before fading into silence.")
    
                input("\nPress Enter to continue...")
    
                print("\nMerchant:")
                print("... All these years, we believed it")
                print("to be nothing more than an ancient relic.")
                print("It was a sacred totem all along.")
    
                print("\nThe curse of Fallen Shadow has been lifted.")
    
                print("\nOld Man:")
                print("Perhaps it was no coincidence that you wandered")
                print("into our village that night.")
                print("Duskhaven will forever be grateful for what you've done.")
    
                input("\nPress Enter to continue...")
    
                # Exit the store and trigger the original victory screen.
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
