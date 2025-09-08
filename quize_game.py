from Quize.quiz_questions import quiz_questions

game_players = {}
current_player = ""

while True:
    print("Welcome back to our quiz game1")
    print("1. Start the game!")

    user_input = int(input("Enter your choice number:> "))

    if user_input == 1:
        player1 = input("Enter player1 name:> ")
        player2 = input("Enter player2 name:> ")
        game_players = {player1: {"game_wins": 0}, player2: {"game_wins": 0}}
        current_player = player1

        for idx, quiz in enumerate(quiz_questions, 1):
            if idx == 1:
                input("Enter to start the game.")
            else:
                input("Press Enter for next question...")

            # print question
            print(f"Q{idx}: {quiz['question']} \n")

            # print options
            for i, opt in enumerate(quiz["options"], 1):
                print(f"{i}. {opt}")

            user_ans = int(input(f"\nChoose your options {current_player} :> "))

            if user_ans > 4:
                print("Please choose the valid option (1/4):> ")
            elif user_ans < 1:
                print("Please choose the valid option (1/4):> ")
            else:
                correct_ans = quiz["answer"]

                if quiz["options"][user_ans - 1] == correct_ans:
                    game_players[current_player]["game_wins"] += 1
                    print("✅ Correct!\n")
                else:
                    print(
                        f"❌ Wrong! your answer is {quiz["options"][user_ans -1]} but Correct answer is: {quiz['answer']}\n"
                    )
                current_player = player1 if current_player == player2 else player2
        # 🎯 Show final scores
    print("\n📊 Final Scores:")
    for player, stats in game_players.items():
        print(f"{player}: {stats['game_wins']} points")
