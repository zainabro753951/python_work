import sys
import os

# root directory ko path me add karo
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Quize.quiz_questions import quiz_questions


class Question:
    def __init__(self, question, options, correct_ans):
        self.question = question
        self.options = options
        self.correct_ans = correct_ans

    def is_correct(self, ans):
        if self.correct_ans.lower() == ans.lower():
            return True
        else:
            return False


class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.current_question = 0

    def has_question_left(self):
        if self.current_question < len(self.questions):
            return True
        else:
            return False

    def get_next_question(self):
        question = self.questions[self.current_question]
        self.current_question += 1
        return question

    def check_ans(self, question, ans):
        current_question = question["question"]
        current_question_opts = question["options"]
        current_question_ans = question["answer"]
        question = Question(
            current_question, current_question_opts, current_question_ans
        )
        if question.is_correct(ans):
            self.score += 1
            print(f"Congrates Your Answer is Correct")
        else:
            print(f"Your Answer is Wrong!")

    def show_score(self):
        print(f"\n🎯 Final Score: {self.score}/{len(self.questions)}")


class Player:
    def __init__(self, name):
        self.name = name


def main():
    print("🎮 Welcome to the Quiz Game!")
    player_name = input("Enter your player name:> ")
    player = Player(player_name)

    quiz = Quiz(quiz_questions)

    while quiz.has_question_left():
        q = quiz.get_next_question()
        print(f"\n{q["question"]}")

        for idx, option in enumerate(q["options"], 1):
            print(f"{idx}. {option}")

        ans_num = input(
            f"Enter your choice number (1/{len(q["options"])}) or press q for quit:> "
        )

        if not ans_num.isdigit() and ans_num.lower() == "q":
            break

        ans = q["options"][int(ans_num) - 1]
        quiz.check_ans(q, ans)

    print(f"\nThanks for playing, {player.name}!")
    quiz.show_score()


if __name__ == "__main__":
    main()
