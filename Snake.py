import turtle 
import time 
import random 

delay = 0.1 
score = 0 
high_score = 0 
# Tracks current screen state: "MENU", "PLAYING", "PAUSED", or "GAME_OVER"
game_state = "MENU"  

# Screen setup 
win = turtle.Screen() 
win.title("Snake") 
win.bgcolor("#1E4620")  
win.setup(width=600, height=600) 
win.tracer(0) 

# Draw Borders
border = turtle.Turtle()
border.speed(0)
border.color("#E3C16F") 
border.pensize(5)
border.penup()
border.goto(-290, 290) 
border.pendown()
for _ in range(4):
    border.forward(580) 
    border.right(90)
border.hideturtle()

# Snake head 
head = turtle.Turtle("circle") 
head.color("#0B3C11")          
head.penup() 
head.goto(0, 0) 
head.direction = "stop" 
head.hideturtle()  # Hidden at startup

# Eyes Setup
left_eye = turtle.Turtle("circle") 
left_eye.color("yellow")       
left_eye.shapesize(stretch_wid=0.25, stretch_len=0.25) 
left_eye.penup() 
left_eye.hideturtle()  

right_eye = turtle.Turtle("circle") 
right_eye.color("yellow") 
right_eye.shapesize(stretch_wid=0.25, stretch_len=0.25) 
right_eye.penup() 
right_eye.hideturtle()  

# Snake tongue
tongue = turtle.Turtle()
tongue.speed(0)
tongue.color("#D62246")        
tongue.pensize(2)
tongue.hideturtle()
tongue.penup()

def position_features(): 
    hx, hy = head.xcor(), head.ycor() 
    if head.direction == "up" or head.direction == "stop": 
        left_eye.goto(hx - 5, hy + 6) 
        right_eye.goto(hx + 5, hy + 6) 
        tongue.clear()
        if head.direction != "stop" and random.choice([True, False]): 
            tongue.penup()
            tongue.goto(hx, hy + 10)
            tongue.pendown()
            tongue.goto(hx, hy + 22)
            tongue.goto(hx - 4, hy + 26)
            tongue.penup()
            tongue.goto(hx, hy + 22)
            tongue.pendown()
            tongue.goto(hx + 4, hy + 26)
    elif head.direction == "down": 
        left_eye.goto(hx + 5, hy - 6) 
        right_eye.goto(hx - 5, hy - 6) 
        tongue.clear()
        if random.choice([True, False]):
            tongue.penup()
            tongue.goto(hx, hy - 10)
            tongue.pendown()
            tongue.goto(hx, hy - 22)
            tongue.goto(hx + 4, hy - 26)
            tongue.penup()
            tongue.goto(hx, hy - 22)
            tongue.pendown()
            tongue.goto(hx - 4, hy - 26)
    elif head.direction == "left": 
        left_eye.goto(hx - 6, hy - 5) 
        right_eye.goto(hx - 6, hy + 5) 
        tongue.clear()
        if random.choice([True, False]):
            tongue.penup()
            tongue.goto(hx - 10, hy)
            tongue.pendown()
            tongue.goto(hx - 22, hy)
            tongue.goto(hx - 26, hy + 4)
            tongue.penup()
            tongue.goto(hx - 22, hy)
            tongue.pendown()
            tongue.goto(hx - 26, hy - 4)
    elif head.direction == "right": 
        left_eye.goto(hx + 6, hy + 5) 
        right_eye.goto(hx + 6, hy - 5) 
        tongue.clear()
        if random.choice([True, False]):
            tongue.penup()
            tongue.goto(hx + 10, hy)
            tongue.pendown()
            tongue.goto(hx + 22, hy)
            tongue.goto(hx + 26, hy - 4)
            tongue.penup()
            tongue.goto(hx + 22, hy)
            tongue.pendown()
            tongue.goto(hx + 26, hy + 4)

# Food 
food = turtle.Turtle("circle") 
food.color("#FF5733") 
food.penup() 
food.goto(0, 100) 
food.hideturtle()  

# Snake body 
segments = [] 

# Score display pen
pen = turtle.Turtle() 
pen.speed(0) 
pen.color("white") 
pen.penup() 
pen.hideturtle() 
pen.goto(0, 260) 

def update_score_display(): 
    pen.clear() 
    if game_state in ["PLAYING", "PAUSED"]:
        pen.write(f"Score: {score} High Score: {high_score}", align="center", font=("Courier", 18, "bold")) 

# User Interface overlay pen
ui_pen = turtle.Turtle()
ui_pen.speed(0)
ui_pen.penup()
ui_pen.hideturtle()
# GRAPHICS ENGINE & CONTROLS
def show_start_menu():
    global game_state
    game_state = "MENU"
    ui_pen.clear()
    
    ui_pen.color("white")
    ui_pen.goto(0, 60)
    ui_pen.write("CLASSIC SNAKE", align="center", font=("Courier", 36, "bold"))
    # Start button background
    ui_pen.goto(-70, -20) 
    ui_pen.pendown()
    ui_pen.color("#D62246") 
    ui_pen.begin_fill()
    for _ in range(2):
        ui_pen.forward(140) 
        ui_pen.right(90)
        ui_pen.forward(40)  
        ui_pen.right(90)
    ui_pen.end_fill()
    ui_pen.penup()
    
    ui_pen.color("white")
    ui_pen.goto(0, -48) 
    ui_pen.write("START", align="center", font=("Courier", 14, "bold"))
    win.update()

def start_game():
    global game_state, score
    ui_pen.clear()
    score = 0
    
    head.goto(0, 0)
    head.direction = "stop"
    tongue.clear()
    position_features()
    
    head.showturtle()
    left_eye.showturtle()
    right_eye.showturtle()
    food.showturtle()
    
    game_state = "PLAYING"
    update_score_display()

def toggle_pause():
    global game_state
    # Only allow pausing/unpausing if we aren't resting in game over or menu states
    if game_state == "PLAYING":
        game_state = "PAUSED"
        food.hideturtle() # Hide elements temporarily so the screen looks clean
        
        ui_pen.color("white")
        ui_pen.goto(0, 20)
        ui_pen.write("GAME PAUSED", align="center", font=("Courier", 28, "bold"))
        ui_pen.goto(0, -20)
        ui_pen.write("Press SPACEBAR to Resume", align="center", font=("Courier", 14, "normal"))
        
    elif game_state == "PAUSED":
        ui_pen.clear()
        food.showturtle()
        game_state = "PLAYING"
        update_score_display()

def show_game_over():
    global game_state
    game_state = "GAME_OVER"       
    pen.clear() 
    
    ui_pen.color("white")
    ui_pen.goto(0, 60)
    ui_pen.write("GAME OVER", align="center", font=("Courier", 32, "bold"))
    ui_pen.goto(0, 10)
    ui_pen.write(f"Final Score: {score}", align="center", font=("Courier", 18, "normal"))
    ui_pen.goto(0, -20)
    ui_pen.write(f"High Score: {high_score}", align="center", font=("Courier", 14, "normal"))
    
    # Red button drawing
    ui_pen.goto(-70, -60) 
    ui_pen.pendown()
    ui_pen.color("#D62246") 
    ui_pen.begin_fill()
    for _ in range(2):
        ui_pen.forward(140) 
        ui_pen.right(90)
        ui_pen.forward(40)  
        ui_pen.right(90)
    ui_pen.end_fill()
    ui_pen.penup()
    
    ui_pen.color("white")
    ui_pen.goto(0, -88) 
    ui_pen.write("TRY AGAIN", align="center", font=("Courier", 14, "bold"))
    win.update()

def handle_clicks(x, y):
    if game_state == "MENU" and -70 <= x <= 70 and -60 <= y <= -20:
        start_game()
    elif game_state == "GAME_OVER" and -70 <= x <= 70 and -100 <= y <= -60:
        for seg in segments:
            seg.goto(1000, 1000)
        segments.clear()
        start_game()

win.onscreenclick(handle_clicks)
# ==========================================

# Movement direction intercepts
def go_up(): 
    if game_state == "PLAYING" and head.direction != "down": head.direction = "up" 
def go_down(): 
    if game_state == "PLAYING" and head.direction != "up": head.direction = "down" 
def go_left(): 
    if game_state == "PLAYING" and head.direction != "right": head.direction = "left" 
def go_right(): 
    if game_state == "PLAYING" and head.direction != "left": head.direction = "right" 

def move(): 
    if head.direction == "up": head.sety(head.ycor() + 20) 
    if head.direction == "down": head.sety(head.ycor() - 20) 
    if head.direction == "left": head.setx(head.xcor() - 20) 
    if head.direction == "right": head.setx(head.xcor() + 20) 
    position_features() 

# Keyboard Listeners
win.listen() 
win.onkeypress(go_up, "Up") 
win.onkeypress(go_down, "Down") 
win.onkeypress(go_left, "Left") 
win.onkeypress(go_right, "Right") 
win.onkeypress(toggle_pause, "space") # Maps pause mechanism toggle to spacebar key

def restyle_snake_body():
    total_segments = len(segments)
    for index, seg in enumerate(segments):
        size_factor = max(0.35, 0.9 - (index / max(20, total_segments)) * 0.5)
        seg.shapesize(stretch_wid=size_factor, stretch_len=size_factor)
        if index % 2 == 0:
            seg.color("#228B22") 
        else:
            seg.color("#32CD32") 

# Load Menu on Application Startup
show_start_menu()

# Main Game Loop
while True: 
    win.update() 

    if game_state == "PLAYING":
        if abs(head.xcor()) > 290 or abs(head.ycor()) > 290: 
            show_game_over()

        if head.distance(food) < 20: 
            x = random.randint(-14, 14) * 20 
            y = random.randint(-14, 14) * 20 
            food.goto(x, y) 
            
            new_segment = turtle.Turtle("circle") 
            new_segment.penup() 
            segments.append(new_segment) 
            restyle_snake_body() 
            
            score += 10 
            if score > high_score: 
                high_score = score 
            update_score_display() 

        for index in range(len(segments) - 1, 0, -1): 
            segments[index].goto(segments[index-1].xcor(), segments[index-1].ycor()) 
        
        # FIXED LINE BELOW
        if len(segments) > 0: 
            segments[0].goto(head.xcor(), head.ycor()) 
            
        move() 

        for seg in segments: 
            if seg.distance(head) < 20: 
                show_game_over()

    time.sleep(delay)
