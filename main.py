import turtle
import time
import random
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Fruit Farm")

width = screen.window_width()
height = screen.window_height()
p_max = width / 2
n_max = width / -2
u_max = height / 2
d_max = height / -2
q_spot_y = (height / -10) * 8
a_spot_x = (width / -10) * 8
a_spot_y = (height / -10) * 6
b_spot_y = (height / -10) * 5
c_spot_y = (height / -10) * 4
d_spot_y = (height / -10) * 3

q_spot = (a_spot_x, q_spot_y)
a_spot = (a_spot_x, a_spot_y)
b_spot = (a_spot_x, b_spot_y)
c_spot = (a_spot_x, c_spot_y)
d_spot = (a_spot_x, d_spot_y)

a = turtle.Turtle()# these 4 are answer choices
b = turtle.Turtle()
c = turtle.Turtle()
d = turtle.Turtle()
q = turtle.Turtle() #question
r = turtle.Turtle() #reward/response?

easier = 0
harder = 0
quest_text 

def q_turtle_presets(): #nested-called
    q.hideturtle()
    q.penup()
    q.color("white", "white")
    q.goto(q_spot)

def question_picker(): #nested-called
    global easier
    global harder
    global question_text
    global current_question_number
    if current_question_number == 0:
        tutorial_mode = True
        #easier += 3
        return
    elif current_question_number >= 3 and current_question_number < 15:
        difficulty_picker = 0
        difficulty_picker = random.randint(1, 3)
        if difficulty_picker in [1, 3]:
            easier += 1
            difficulty_picker = 0
            return
        elif difficulty_picker == 2:
            harder += 1
            difficulty_picker = 0
            return
        #check if stuck at 0.
    elif current_question_number >= 15:
        difficulty_picker = "n/a"
        difficulty_picker = random.choice("easy", "hard", "hard")
        if difficulty_picker == "easy":
            easier += 1
            difficulty_picker = "n/a"
            return
        elif difficulty_picker == "hard":
            harder += 1
            difficulty_picker = "n/a"
            return
    # if easier == 0:
    #     easier += 1
    #     return
    #forgot what that part was for ^

def question_master():
    global easier
    global harder
    global easy_question
    global hard_question
    if easier > 0:
        #easy_list = 
        easy_question = random.randint(1, 10)
        if easy_question == 1:
            q.write("Question: Is orange juice predominantly a breakfast or dinner juice?", align = "left", font = ("Impact", 30, "bold"))
        if easy_question == 2:
            q.write("Question: What is one way to make juice?", align = "left", font = ("Impact", 30, "bold"))
    elif harder > 0:
        hard_question = random.randint(1, 10)
        if hard_question == 1:
            q.write("Question: Is soup a juice?", align = "left", font = ("Impact", 30, "bold"))
        if hard_question == 2:
            q.write("Question: How do most people drink their juice (temperatures)?", align = "left", 30 ,"bold")
        if hard_question == 3:
            q.write("Question: The first juice ever made was likely...", align = "left", font = ("Impact", 30, "bold"))
        if hard_question == 4:
            q.write("Question: Will you get Juiceosis (fake disease) from drinking 5-year-old juice??", align = "left", font = ("Impact", 30, "bold"))
        if hard_question == 5:
            q.write("Question: Is peach juice a thing?", align = "center", font = ("Impact", 30, "bold"))
        if hard_question == 6:
            q.write("QUestion: Which is fake: honey juice or honeymelon?", align = "center", font = ("Impact", 30, "bold"))
        if hard_question == 7:
            q.write("Question: What is one way to make juice?", align = "center", font = ("Impact", 30, "bold"))
        if hard_question == 8:
            q.write("Is milk a juice?", align = "left", font = ("Impact", 30, "bold"))
        if hard_question == 9:
            q.write("Which juice is claimed to be the most popular?", align = "left", font = ("Impact", 30, "bold"))

def question_load(): #manual call
    global q_key_pressed
    global tutorial_mode
    global current_question_number
    global easier
    global harder
    global question_text
    global hard_question
    global easy_question
    global previous_question_number
    global current_question_number
    previous_question_number = current_question_number - 1
    if (current_question_number) > 3:
        q_turtle_presets()
        question_picker()
    elif tutorial_mode == True:  #elif or just if??
        #current_question_number += 1
        if current_question_number == 0:
            q.write("Select any answer (they're all correct) and explore the screen!", align = "left", font = ("Impact", 30, "bold"))
        elif current_question_number == 1:
            q.write("Tutorial Question: What is a key ingredient in apple juice??", align = "left", font = ("Impact", 30, "bold"))
        elif current_question_number == 2:
            q.write("Tutorial Question: Which of the following juices is a cold color?", align = "left", font = ("Impact", 30, "bold"))
        elif current_question_number == 3:
            q.write("Tutorial QUestion: What is one kitchen appliance that you can use to make juice?", align = "left", font = ("Impact", 30, "bold"))

    else:
        question_picker()
        q.write(question_text, align = "left", font = ("Impact", 30, "bold"))
        if easier > 0:
            easier -= 1
            #return
        elif harder > 0:
            harder -= 1
            #return
    q.write(question_text)


def a_choice_load(): #manual call
    global q_key_pressed  #question requested
    global correct
    global incorrect
    global tutorial_mode
    global a_key_clicked
    a_key_clicked = True
    a.hideturtle()
    a.shape("square")
    a.shapesize(stretch_wid = 50, stretch_len = 20, outline = 1)
    a.color("gray", "gray")
    a.penup()
    a.goto(a_spot)
    a.showturtle()
    a.hideturtle()
    a.seth(0)
    a.forward(5)
    if tutorial_mode == True:
        a.write("<Press a to select>", align = "left", font = ("Courier New", 20, "normal"))
    else:
        a.write(a_choice_text, align = "left", font = ("Courier New", 20, "normal"))

def a_choice_wrong():
    global correct
    global incorrect
    global tutorial_mode

def a_choice_selected():
    global correct
    global incorrect
    global choice_selected
    choice_selected = 
    if 

screen.listen()
screen.onkey(question_load, "q")
screen.onkey(a_choice_load, "a")

question_load()
a_choice_load()


screen.mainloop()