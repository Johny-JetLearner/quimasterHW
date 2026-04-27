import pgzrun
import random
WIDTH = 444
HEIGHT = 444
questions = []
q_file = "questions.txt"
moving_box = Rect(0, 0, 444, 80)
question_box = Rect(0, 100, 344, 90)
answer_box1 = Rect(0, 200, 144, 80)
answer_box2 = Rect(200, 200, 144, 80)
answer_box3 = Rect(0, 300, 144, 80)
answer_box4 = Rect(200, 300, 144, 80)
skip_box = Rect(360, 200, 80, 180)
timer_box = Rect(360, 110, 80, 80)
def question_reader():
    global questions
    file_holder = open(q_file, "r")
    for i in file_holder:
        questions.append(i.strip())
    file_holder.close()
    print(questions)
def question():
    if questions:
        return questions.pop(0).split(",")
def draw():
    screen.clear()    
    screen.draw.filled_rect(moving_box, "blue")
    screen.draw.textbox("Computer Basics Quiz", moving_box, color="black")    
    screen.draw.filled_rect(question_box, "white")
    screen.draw.filled_rect(answer_box1, "green")
    screen.draw.filled_rect(answer_box2, "green")
    screen.draw.filled_rect(answer_box3, "green")
    screen.draw.filled_rect(answer_box4, "green")    
    screen.draw.filled_rect(skip_box, "yellow")
    screen.draw.filled_rect(timer_box, "red")
    if question_storer:
        screen.draw.textbox(question_storer[0], question_box, color="black")
        screen.draw.textbox(question_storer[1], answer_box1, color="black")
        screen.draw.textbox(question_storer[2], answer_box2, color="black")
        screen.draw.textbox(question_storer[3], answer_box3, color="black")
        screen.draw.textbox(question_storer[4], answer_box4, color="black")    
    screen.draw.textbox("SKIP", skip_box, color="black", angle=-90)
    screen.draw.textbox("7", timer_box, color="black")
question_reader()
question_storer = question()
print(question_storer)
pgzrun.go()