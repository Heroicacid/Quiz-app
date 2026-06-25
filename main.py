from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
from ui import QuizInterface

question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)


quiz = QuizBrain(question_bank)

#by passing in the quiz_brain object in the ui(quiz_ui) we can call the method in that class.
#ui and quiz_brain are in different classes but by passing in their object into each other (here
# we passed the quiz brain object into the ui) we can use and call quiz_brain's methods in ui class
quiz_ui = QuizInterface(quiz)
# quiz_ui.canvas.itemconfig()

#we have to comment out this while loop in order for the ui to work properly
# while quiz.still_has_questions():
#     quiz.next_question()

print("You've completed the quiz")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")
