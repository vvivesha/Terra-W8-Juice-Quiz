import tkinter as tk
import turtle
import time
import random
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Fruit Farm")
# root = tk.Tk()
# root.geometry("400x200")

width = screen.window_width()
height = screen.window_height()
p_max = width / 2
n_max = width / -2
u_max = height / 2
d_max = height / -2
q_spot_y = (height / 10) * 2
#a_spot_x = (width / 19) * 8
a_spot_x = 0   #kinda useless, now...?????
a_spot_y = q_spot_y - 20
#a_spot_y = (height / 10) * 2
b_spot_y = a_spot_y - 100
c_spot_y = b_spot_y - 50
d_spot_y = c_spot_y - 50
#b_spot_y = (height / 10) * 5
#c_spot_y = (height / 10) * 4
#d_spot_y = (height / 10) * 3

#q_spot = (a_spot_x, q_spot_y)
#q_spot = (a_spot_x, q_spot_y)
#a_spot = (a_spot_x, a_spot_y)
a_spot = (((width / 2) - 50), a_spot_y)
a_spot_x2 = ((width / 2) - 50)
b_spot = (a_spot_x, b_spot_y)
c_spot = (a_spot_x, c_spot_y)
d_spot = (a_spot_x, d_spot_y)
q_spot = (a_spot_x2 - 75, a_spot_y)

a = turtle.Turtle()# these 4 are answer choices
b = turtle.Turtle()
c = turtle.Turtle()
d = turtle.Turtle()
q = turtle.Turtle() #question
r = turtle.Turtle() #reward/response?

easier = 0
harder = 0
question_text = "N/A"
current_question_number = 0
easy_question = 0
hard_question = 0
q_key_pressed = False #is this really being used...
tutorial_mode = True
previous_question_number = -1
correct = False #need to work on using
#incorrect = #need to work on using also
a_key_clicked = False

#loading!!
question_load_done = False
a_ready = False
b_ready = False
c_ready = False
d_ready = False
load_done = False

#answer choices:
choice_validity = False
correct_choice = "N/A"
incorrect_choice = "N/A"
no_msgs = ["brotha..", "broski that was ez tho..", "im offended.", "the door is right there btw", "you are WRONG.", "eugh", "ughh", "-_-", "ok-", "better luck next time", "AHAHAHAHAHAHAHAH", "congratulations, u phailed"]
yes_msgs = ["CORREEEECCT!", "okaaay champ!", "ayyy", "Okay genius!", ":D yaaa", "congrats", "wait are u using cheats tho-", "I had faith in the right person", "yay", "THANK YOU", "FINALLYYYY", "aaaaaaaa u did it!"]
correct_msg = random.choice(yes_msgs)
wrong_msg = random.choice(no_msgs)

a_choice_text = "N/A"
b_choice_text = "N/A"
c_choice_text = "N/A"
d_choice_text = "N/A"

def q_turtle_presets(): #nested-called
    q.hideturtle()
    q.penup()
    q.color("black", "black")
    q.goto(q_spot) #???
    #screen.bgcolor("green")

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
            question_master()
            return
        elif difficulty_picker == 2:
            harder += 1
            difficulty_picker = 0
            question_master()
            return
        #check if stuck at 0.
    elif current_question_number >= 15:
        difficulty_picker = "n/a"
        difficulty_picker = random.choice(["easy", "hard", "hard"])
        if difficulty_picker == "easy":
            easier += 1
            difficulty_picker = "n/a"
            question_master()
            return
        elif difficulty_picker == "hard":
            harder += 1
            difficulty_picker = "n/a"
            question_master()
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
    global question_text
    global current_question_number
    if current_question_number == 0:
        question_text = "Tutorial Queston: Does juice usually include seeds/solid parts?"
    if easier > 0:
        #easy_list = 
        easy_question = random.randint(1, 10)
        if easy_question == 1:
            question_text = "Question: Is orange juice predominantly a breakfast or dinner juice?"
        if easy_question == 2:
            question_text = "Question: What is one way to make juice?"
    elif harder > 0:
        hard_question = random.randint(1, 10)
        if hard_question == 1:
            question_text = "Question: Is soup a juice?"
        if hard_question == 2:
            question_text = "Question: How do most people drink their juice (temperatures)?"
        if hard_question == 3:
            question_text = "Question: The first juice ever made was likely..."
        if hard_question == 4:
            question_text = "Question: Will you get Juiceosis (fake disease) from drinking 5-year-old juice??"
        if hard_question == 5:
            question_text = "Question: Is peach juice a thing?"
        if hard_question == 6:
            question_text = "QUestion: Which is fake: honey juice or honeymelon?"
        if hard_question == 7:
            question_text = "Question: What is one way to make juice?"
        if hard_question == 8:
            question_text = "Is milk a juice?"
        if hard_question == 9:
            question_text = "Which juice is claimed to be the most popular?"
    return

def question_load(): #manual call
    global q_key_pressed
    global tutorial_mode
    global easier
    global harder
    global question_text
    global hard_question
    global easy_question
    global previous_question_number
    global current_question_number
    global question_load_done
    previous_question_number = current_question_number - 1
    #screen.bgcolor("blue")
    q_turtle_presets()
    #screen.bgcolor("white")
    if current_question_number > 3:
        question_picker()
    if tutorial_mode == True:  #elif or just if??
        #screen.bgcolor("orange")
        #current_question_number += 1
        if current_question_number == 0:
            # #q.clear()
            # screen.bgcolor("yellow")
            # #time.sleep(1.5)
            # #a.goto(q_spot)
            # a.write("hiiiii", align = "center", font = ("Verdana", 20, "bold"))
            # #q.write("Select any answer \n(they're all correct) \nand explore the screen!", align = "center", font = ("Verdana", 20, "bold"))
            # question_text = "Select any answer \n(they're all correct) \nand explore the screen!"
            # question_load_done = True
            # #return
            current_question_number = 1
        if current_question_number == 1:
            q.clear()
            #q.write("Tutorial Question: What is a key ingredient in apple juice??", align = "center", font = ("Verdana", 20, "bold"))
            question_text = "Tutorial Question: \nWhat is a key ingredient \nin apple juice??"
            #return
        elif current_question_number == 2:
            q.clear()
            #q.write("Tutorial Question: Which of the following juices is a cold color?", align = "center", font = ("Verdana", 20, "bold"))
            question_text = "Tutorial Question: Which of the following juices is a cold color?"
            #return
        elif current_question_number == 3:
            q.clear()
            #q.write("Tutorial Question: What is one kitchen appliance that you can use to make juice?", align = "center", font = ("Verdana", 20, "bold"))
            question_text = "Tutorial Question: What is one kitchen appliance that you can use to make juice?"
        #screen.bgcolor("white")
        q.write(question_text, align = "center", font = ("Verdana", 20, "normal"))
        question_load_done = True
        return
    else:
        question_picker()
        q.write(question_text, align = "center", font = ("Verdana", 20, "normal"))
        question_load_done = True
        if easier > 0:
            easier -= 1
            #return
            #screen.bgcolor("pink")
            return
        elif harder > 0:
            harder -= 1
            #return
            #screen.bgcolor("pink")
            return

def choice_validifier():
    global correct_choice
    global choice_validity
    if choice_validity == 1:
        correct_choice = "a"
    if choice_validity == 2:
        correct_choice = "b"
    if choice_validity == 3:
        correct_choice = "c"
    if choice_validity == 4:
        correct_choice = "d"
    return

def a_turtle_presets():
    global a_ready
    a.hideturtle()
    a.shape("square")
    a.shapesize(stretch_wid = 2, stretch_len = 18, outline = 1)
    a.color("black", "white")
    a.penup()
    #screen.bgcolor("pink")
    #a.goto(a_spot)
    a.goto(((width / 2) - 135), 20)
    #a.showturtle()
    #a.hideturtle()
    a.seth(0)
    a.forward(5)
    a.stamp()
    a_ready = True
    return


def answer_a_text():
    global current_question_number
    global a_ready
    global a_choice_text
    global correct_choice
    global incorrect_choice
    global choice_validity
    global a_choice_text
    #screen.bgcolor("brown")
    #a.clear()
    # if a_ready == False:
    if current_question_number == 0:
        current_question_number = 1  #wanna skip the part that it ='s 0.
        # a_choice_text = "Try pressing a on your keyboard!"
        # a_ready = True #working?
    if current_question_number == 1:
        correct_choice = "a" #correct = self
        #a_choice_text = "Predominantly breakfast"
        a_choice_text = "Apples"
        a_ready = True
        #a.color("black", "green")
        return
        #answer_b_text()
    if current_question_number == 2:
        choice_validity = random.randint(1, 4)
        choice_validifier()
        if correct_choice == "a":
            a_choice_text = "Prune juice"
            correct_choice = "a"
        #if choice_validity in [2, 3, 4]:
        if correct_choice != "a":
            a_choice_text = "Apple juice"
            choice_validifier()
        #return
        if current_question_number == 3: 
            choice_validity - random.randint(1, 4)
            choice_validifier()
            if correct_choice == "a":
                a_choice_text = "Squeezing the fruit (ex: lemons)"
            #if choice validity in [2, 3, 4]:
            if correct_choice != "a":
                a_choice_text = "Rolling the fruit on the counter"
                choice_validifier()
                #a_turtle_presets()
                a_ready = True
    return
    if a_ready == True:
        a_turtle_presets()
        #screen.bgcolor("black")
        return
        #answer_b_text()

def b_turtle_presets():
    global b_ready
    b.hideturtle()
    b.shape("square")
    b.shapesize(stretch_wid = 2, stretch_len = 18, outline = 1)
    b.color("black", "white")
    #b.penup()
    b.penup() #?? or wait a bit for testing's sake..??
    #screen.bgcolor("purple")
    #b.goto(b_spot)
    b.goto(((width / 2) - 135), -30)
    b.seth(0)
    b.forward(5)
    b.stamp()
    b_ready = True
    return

def answer_b_text():
    global b_ready
    global current_question_number
    global incorrect_choice
    global correct_choice
    global choice_validity
    global b_choice_text
    # if b_ready == False:
    if current_question_number == 0:
        # b_choice_text = "or you can press b!"
        #b_ready = True
        current_question_number = 1
    if current_question_number == 1:
        b.color("black", "green")
        b.stamp()
        #b_choice_text = "Predominantly used for lunch"
        b_choice_text = "Peach(es)"
        # correct_choice = "a"
        b_ready = True
        return
    if b_ready == True:
        b_turtle_presets()
        return

def c_turtle_presets():
    global c_ready
    c.hideturtle()
    c.shape("square")
    c.shapesize(stretch_wid = 2, stretch_len = 18, outline = 1)
    c.color("black", "white")
    c.penup()  #wait..? or nah?
    #screen.bgcolor("red")
    c.goto(((width / 2) - 135), -80)
    c.seth(0)
    c.forward(5)
    c.stamp()
    c_ready = True
    return

def answer_c_text():
    global c_ready
    global current_question_number
    global incorrect_choice
    global correct_choice
    global c_choice_text
    global choice_validity
    # if c_ready == False:
    if current_question_number == 0:
        current_question_number = 1
    if current_question_number == 1:
        c.color("black", "green")
        c.stamp()
        c_choice_text = "Pomegranates"
        c_ready = True
        return
    if c_ready == True:
        c_turtle_presets()
        return

def d_turtle_presets():
    global d_ready
    d.hideturtle()
    d.shape("square")
    d.shapesize(stretch_wid = 2, stretch_len = 18, outline = 1)
    d.color("black", "white")
    d.penup()
    #screen.bgcolor("green")
    d.goto(((width / 2) - 135), -130)
    d.seth(0)
    d.forward(5)
    d.stamp()
    #d.showturtle()
    d_ready = True
    return

def answer_d_text():
    global d_ready
    global current_question_number
    global d_choice_text
    global incorrect_choice
    global correct_choice
    global choice_validity
    # if d_ready == False:
    if current_question_number == 0:
        current_question_number = 1
    if current_question_number == 1:
        d.color("black", "green")
        d.stamp()
        d_choice_text = "Avocado"
        d_ready = True
        return
    if d_ready == True:
        d_turtle_presets()
        return

def a_choice_load(): #manual call
    #global q_key_pressed  #question requested
    #global correct
    #global incorrect
    global tutorial_mode
    #global a_key_clicked
    global a_ready
    global a_choice_text
    #a_key_clicked = True
    #screen.bgcolor("green")
    a_turtle_presets()
    tutorial_mode = False
    if tutorial_mode == True:
        #screen.bgcolor("red")
        a.goto(((width / 2) - 135), 0)
        #a.clear()
        a.write("<Press a to select>", align = "center", font = ("Courier New", 20, "normal"))
        a.goto(((width / 2) - 135), 20)
        a_ready = True
        return
    else:
        #screen.bgcolor("green")
        answer_a_text()
        #screen.bgcolor("blue")
        a.goto(((width / 2) - 135), 0)
        a.write(a_choice_text, align = "center", font = ("Courier New", 20, "normal"))
        a_ready = True
        #screen.bgcolor("black")
        return

def b_choice_load():
    global tutorial_mode
    global b_ready
    global b_choice_text
    b_turtle_presets()
    tutorial_mode = False
    if tutorial_mode == True:
        #b.clear()
        b.goto(((width / 2) - 135), -50)
        b.write("<Press b to select>", align = "center", font = ("Courier New", 20, "normal"))
        b.goto(((width / 2) - 135), -30)
        b_ready = True
        return
    else:
        answer_b_text()
        b.goto(((width / 2) - 135), -50)
        b.write(b_choice_text, align = "center", font = ("Courier New", 20, "normal"))
        b_ready = True
        return

def c_choice_load():
    global tutorial_mode
    global c_ready
    global c_choice_text
    c_turtle_presets()
    tutorial_mode = False
    if tutorial_mode == True:
        #c.clear()
        c.goto(((width / 2) - 135), -100)
        c.write("<Press c to select>", align = "center", font = ("Courier New", 20, "normal"))
        c.goto(((width / 2) - 135), -80)
        c_ready = True
        return
    else:
        answer_c_text()
        c.goto(((width / 2) - 135), -100)
        c.write(c_choice_text, align = "center", font = ("Courier New", 20, "normal"))
        c_ready = True
        return

def d_choice_load():
    global tutorial_mode
    global d_ready
    global d_choice_text
    tutorial_mode = False
    d_turtle_presets()
    if tutorial_mode == True:
        #d.clear()
        # d.penup()
        # d.seth(0)
        # d.right(90)
        # d.forward(25)
        d.goto(((width / 2) - 135), -150)
        d.write("<Press d to select>", align = "center", font = ("Courier New", 20, "normal"))
        d.goto(((width / 2) - 135), -130)
        d_ready = True
        return
    else:
        answer_d_text()
        d.goto(((width / 2) - 135), -150)
        d.write(d_choice_text, align = "center", font = ("Courier New", 20, "normal")) 
        d_ready = True
        return
# def a_choice_wrong():
#     global correct
#     #global incorrect
#     global tutorial_mode

def a_choice_selected():
    global correct
    #global incorrect
    #global choice_selected
    global choice_validity
    global correct_msg
    global wrong_msg
    global yes_msgs #do i even have to globalize these 2 list-varaibles...?? meh. (xd)
    global no_msgs
    global correct_choice
    global current_question_number
    #choice_selected = 
    #if 
    a_turtle_presets()
    if current_question_number == 1:
        correct_choice = "a"
        choice_validity = 1
        #return
    #if current_question_number != 1:
    if choice_validity == 1:
        correct_choice = "a"
        #a.clear()
        a.color("green", "green")
        a.stamp()
        a.color("black", "black")
        a.write(correct_msg)
    if choice_validity != 1:
        choice_validifier()
        #a.clear()
        a.color("red", "red")
        a.stamp()
        a.color("black", "black")
        a.write(wrong_msg, align = "center", font = ("Courier New", 20, "normal"))
    # if correct_choice == "a":
    return

def b_choice_selected():
    global correct
    global choice_validity
    global correct_msg
    global wrong_msg
    global yes_msgs
    global no_msgs
    global current_question_number
    global correct_choice
    b_turtle_presets()
    if current_question_number == 1:
        correct_choice = "a"
        #return
    # if current_question_number != 1:
    if choice_validity == 2:
        correct_choice = "b"
        #b.clear()
        b.color("green", "green")
        b.stamp()
        b.color("black", "black")
        b.write(correct_msg)
    if choice_validity != 2:
        choice_validifier()
        #b.clear()
        b.color("red", "red")
        b.stamp()
        b.color("black", "black")
        b.write(wrong_msg, align = "center", font = ("Courier New", 20, "normal"))
    return

def c_choice_selected():
    global correct
    global choice_validity
    global correct_msg
    global wrong_msg
    global yes_msgs
    global no_msgs
    global current_question_number
    global correct_choice
    c_turtle_presets()
    if current_question_number == 1:
        correct_choice = "a"
        #return
    # if current_question_number != 1:
    if choice_validity == 3:
        correct_choice = "c"
        #c.clear()
        c.color("green", "green")
        c.stamp()
        c.color("black", "black")
        c.write(correct_msg)
    if choice_validity != 3:
        choice_validifier()
        #c.clear()
        c.color("red", "red")
        c.stamp()
        c.color("black", "black")
        c.write(wrong_msg, align = "center", font = ("Courier New", 20, "normal"))
    return

def d_choice_selected():
    global correct
    global choice_validity
    global correct_msg
    global wrong_msg
    global yes_msgs
    global no_msgs
    global current_question_number
    global correct_choice
    d_turtle_presets()
    if current_question_number == 1:
        correct_choice = "a"
        #return
    # if current_question_number != 1:
    if choice_validity == 4:
        correct_choice = "d"
        #d.clear()
        d.color("green", "green")
        d.stamp()
        d.color("black", "black")
        d.write(correct_msg)
        choice_validifier()
    if choice_validity != 4:
        #d.clear()
        d.color("red", "red")
        d.stamp()
        d.color("black", "black")
        d.write(wrong_msg, align = "center", font = ("Courier New", 20, "normal"))
    return
            

def frequent_check():
    if question_load_done == True:
        #screen.bgcolor("pink")
        screen.listen()
        #screen.onkey(question_load, "q")  #??? should leave or get ride/move it...??
        screen.onkey(a_choice_selected, "a")
        screen.listen()
        screen.onkey(b_choice_selected, "b")
        screen.listen()
        screen.onkey(c_choice_selected, "c")
        screen.listen()
        screen.onkey(d_choice_selected, "d")
        # screen.onkey(b_choice_load, "b")
        # screen.onkey(c_choice_load, "c")
        # screen.onkey(d_choice_load, "d")
        ##screen.ontimer(frequent_check, 500)
    return

# screen.listen()
# screen.onkey(a_choice_selected, "a")

def step_checker():
    global question_load_done
    global a_ready
    global b_ready
    global c_ready
    global d_ready
    global load_done
    #screen.bgcolor("red")
    if load_done == True:
        # screen.bgcolor("yellow")
        # screen.listen()
        # screen.onkey(a_choice_selected, "a")
        # screen.onkey(b_choice_selected, "b")
        # screen.onkey(c_choice_selected, "c")
        # screen.onkey(d_choice_selected, "d")
        frequent_check()
    if load_done == False:
        #screen.bgcolor("blue")
        if question_load_done == True:
            #screen.bgcolor("orange")
            a_choice_load()
            ##answer_a_text()
            if a_ready == True:
                a_ready = False
                tutorial_mode = False
                a_choice_load()
                if a_ready == True:
                    b_choice_load()
                    if b_ready == True:
                        c_choice_load()
                        question_load_done = False
                        if c_ready == True:
                            d_choice_load()
                            question_load_done = False
                            if d_ready == True:
                                question_load_done = True
                                load_done = True
                                #frequent_check()             
    # if load_done == True:
    #     frequent_check()
    #screen.bgcolor("blue")
    frequent_check()
    screen.ontimer(step_checker, 500)

def load_complete():
    global load_done
    #screen.bgcolor("purple")
    if load_done == True:
        step_checker()
        screen.ontimer(load_complete, 500)

load_complete()

def new_question():
    screen.bgcolor("blue")
    question_load()
    step_checker()

# screen.listen()
# screen.onkey(new_question, "q")
q_turtle_presets()
question_load()
#a_choice_load()
step_checker()

#screen.bgcolor("purple")


#frequent_check()


# screen.listen()
# screen.onkey(question_load, "q")
# screen.onkey(a_choice_load, "a")



#root.mainloop()
screen.mainloop()