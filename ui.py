"""Here, we are trying to make the ui in a separated class"""
"""this module is responsible for putting te things created in quiz_brain on display"""
from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"


class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        #we pass the quiz_brain (object) in here so we can call the methods in that class.
        #normally when we just pass in the quiz_brain thing, the method does not know the type of quiz_brain
        #so we distinguish what it is by importing it from the relevant class and inform the init function that this
        # is an object from quiz_brain module
        self.quiz = quiz_brain
        #window
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx= 20, pady= 20, bg= THEME_COLOR)

        #Canvas
        self.canvas = Canvas(width= 300, height= 250)
        self.question_text = self.canvas.create_text(150, 125,
                                                     text="The Question",
                                                     fill=THEME_COLOR ,
                                                     font=("Arial", 20, "italic"),
                                                     width= 280)

        #adding the single "pady" causes the items to space out
        self.canvas.grid(column= 0, row= 1, columnspan= 2, pady= 50)


        #score counter
        self.score_label = Label(text= f"Score= 0", bg= THEME_COLOR, fg= "white", font= ("Arial", 10, "normal"))
        self.score_label.grid(column= 1, row= 0)

        #buttons
        check_image = PhotoImage(file= "images/true.png")
        self.check_button = Button(image= check_image, highlightthickness= 0, command= self.true_answer)
        self.check_button.grid(column= 1, row= 2)

        cross_image = PhotoImage(file= "images/false.png")
        self.cross_button = Button(image= cross_image, highlightthickness= 0, command= self.false_answer)
        self.cross_button.grid(column= 0, row= 2)


        self.get_next_question()


        self.window.mainloop()

    def get_next_question(self):
        """this method will tap into the quiz_brain and call next_question()"""
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text= f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text= q_text)
        else:
            self.canvas.itemconfig(self.question_text, text= "Thi is the End!")
            #disabling the buttons when we reach the end of the quiz
            self.check_button.config(state= "disabled")
            self.cross_button.config(state="disabled")

    def true_answer(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)
        #or
        # self.give_feedback(self.quiz.check_answer("True"))

    def false_answer(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self, is_right: bool):
        #we can't use time.sleep because it messes with window.mainloop
        #we can set the data type of is_right to bool but it's clear that it's a bool because we
        # have set the is_right parameter name after the is_right we receive from the true and false_answer functions
        if is_right:
            self.canvas.config(bg= "green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)




