import random


def new_number():
    return random.randrange(1, 1001)


original_num = new_number()

player1 = input("Enter your player1 name:> ")
player2 = input("Enter your player2 name:> ")

score = {
    player1: {"retries": 0, "winning_games": 0},
    player2: {"retries": 0, "winning_games": 0},
}

current_player = player1


def guess_checking(current_player, next_player):
    global original_num  # taake hum reset kar saken

    # Har attempt increment karo
    score[current_player]["retries"] += 1
    number = int(input(f"{current_player}, guess the number between 1 to 1000:> "))

    if number > original_num:
        print("❌ Your guess is greater than the actual number.")
        return next_player
    elif number < original_num:
        print("❌ Your guess is lower than the actual number.")
        return next_player
    else:
        print(
            f"🎉 Congratulations {current_player}, you guessed the number in {score[current_player]['retries']} attempts!"
        )
        score[current_player]["winning_games"] += 1

        # Scoreboard dikhayein
        print("\n📊 Current Scoreboard:")
        for player, stats in score.items():
            print(player, stats)
            print(
                f"{player}: Wins={stats['winning_games']}, Attempts={stats['retries']}"
            )

        # Poochho phir se khelna hai ya nahi
        again = input("\nDo you want to play again? (y/n): ").lower()
        if again == "y":
            # Reset attempts aur naya number
            score[player1]["retries"] = 0
            score[player2]["retries"] = 0
            original_num = new_number()
            return next_player
        else:
            print("\n🏆 Final Scoreboard:")
            for player, stats in score.items():
                print(
                    f"{player}: Wins={stats['winning_games']}, Attempts={stats['retries']}"
                )
            return False


# Game loop
while True:
    if not current_player:  # agar guess_checking False return kare
        break
    if current_player == player1:
        current_player = guess_checking(current_player, player2)
    else:
        current_player = guess_checking(current_player, player1)
