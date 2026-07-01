#importing the turtle library------------------------------------------
import turtle

#Window Setup-------------------------------------------------
Window =turtle.Screen()
Window.title("Ping Pong By AbdElrhman Mahmoud")
Window.setup(width=800 , height=600)
Window.tracer(0)
Window.bgcolor(0.3,0.3,0.3)

#Setup game object----------------------------------------
#ball
ball =turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("Green")
#Scale Factor * defult size(20px * 20px)
ball.shapesize(stretch_len=1 , stretch_wid=1)
ball.penup()
ball.goto(x=0 , y=0)
#Ball movement-------------------------------------------------
dx = 1
dy = 1
ball_speed = 0.5

center_line= turtle.Turtle()
center_line.speed(0)
center_line.shape("square")
center_line.color("White")
center_line.shapesize(stretch_len=.1 , stretch_wid=25)
center_line.penup()
center_line.goto(0,0)

#first player
First_player=turtle.Turtle()
First_player.speed(0)
First_player.shape("square")
First_player.color("blue")
First_player.shapesize(stretch_len=1 , stretch_wid=5)
First_player.penup()
First_player.goto(-350, 0)

#secound player
Secound_player=turtle.Turtle()
Secound_player.speed(0)
Secound_player.shape("square")
Secound_player.color("red")
Secound_player.shapesize(stretch_len=1 , stretch_wid=5)
Secound_player.penup()
Secound_player.goto(350, 0)


#Score text
Score=turtle.Turtle()
Score.color("yellow")
Score.penup()
Score.goto(x=0 , y=260)
Score.write("First Player : 0                                 Secound Player : 0", align="Center", font=("Alexandria", 14, "normal"))
Score.hideturtle()
p1_score , p2_score = (0, 0)

#Players Movement-------------------------------------------------
def First_player_up():
    y = First_player.ycor()
    y += 20
    First_player.sety(y)

def First_player_down():
    y = First_player.ycor()
    y -= 20
    First_player.sety(y)

def Secound_player_up():
    y = Secound_player.ycor()
    y += 20
    Secound_player.sety(y)

def Secound_player_down():
    y = Secound_player.ycor()
    y -= 20
    Secound_player.sety(y)

#Keyboard bindings
Window.listen()
Window.onkeypress(First_player_up, "w")
Window.onkeypress(First_player_down, "s")
Window.onkeypress(Secound_player_up, "Up")
Window.onkeypress(Secound_player_down, "Down")




#Game loop-----------------------------------------------------
while True:
    Window.update()
    #Move the ball
    ball.setx(ball.xcor() + dx * ball_speed)
    ball.sety(ball.ycor() + dy * ball_speed)
    #Border checking
    if ball.ycor() > 290:
        ball.sety(290)
        dy *= -1
    if ball.ycor() < -290:
        ball.sety(-290)
        dy *= -1
    if ball.xcor() > 390:
        ball.goto(0, 0)
        dx *= -1
        Score.clear()
        p1_score += 1
        Score.write(f"First Player : {p1_score}                                 Secound Player : {p2_score}", align="center", font=("Alexandria", 14, "normal"))
    if ball.xcor() < -390:
        ball.goto(0, 0)
        dx *= -1
        Score.clear()
        p2_score += 1
        Score.write(f"First Player : {p1_score}                                 Secound Player : {p2_score}", align="center", font=("Alexandria", 14, "normal"))   
    #Collisions with the paddles   
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < Secound_player.ycor() + 50 and ball.ycor() > Secound_player.ycor() - 50):
        ball.setx(340)
        dx *= -1
    if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < First_player.ycor() + 50 and ball.ycor() > First_player.ycor() - 50):
        ball.setx(-340)
        dx *= -1
        Score.clear()
