import turtle
import random

# Screen setup
wn = turtle.Screen()
wn.title("Ping Pong Game")
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

# Paddle A
paddle_a = turtle.Turtle()
paddle_a_speed = 0
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-350, 0)

# Paddle B (AI)
paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)

# CONSTANT SPEED
SPEED = 0.3
ball.dx = SPEED
ball.dy = SPEED

# Score
score_a = 0
score_b = 0

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A: 0  Player B: 0", align="center", font=("Courier", 16, "normal"))

# Paddle movement
def paddle_a_up():
    global paddle_a_speed
    paddle_a_speed = 0.5   # smooth speed

def paddle_a_down():
    global paddle_a_speed
    paddle_a_speed = -0.5

def stop_paddle():
    global paddle_a_speed
    paddle_a_speed = 0

# Keyboard binding
wn.listen()
wn.onkeypress(paddle_a_up, "w")
wn.onkeypress(paddle_a_down, "s")

wn.onkeyrelease(stop_paddle, "w")
wn.onkeyrelease(stop_paddle, "s")
# Main game loop
while True:
    wn.update()

    # Smooth paddle movement
    paddle_a.sety(paddle_a.ycor() + paddle_a_speed)

    # Keep inside screen
    if paddle_a.ycor() > 250:
        paddle_a.sety(250)
    if paddle_a.ycor() < -250:
        paddle_a.sety(-250)


    # AI Movement (with imperfection)
    if ball.dx > 0:
        distance = 350 - ball.xcor()
        target_y = ball.ycor() + (ball.dy * distance * 0.1)
        target_y += random.randint(-20, 20)

        if paddle_b.ycor() < target_y and paddle_b.ycor() < 250:
            paddle_b.sety(paddle_b.ycor() + 1)
        elif paddle_b.ycor() > target_y and paddle_b.ycor() > -250:
            paddle_b.sety(paddle_b.ycor() - 1)

    # Move ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Top & Bottom collision
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy = -SPEED

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy = SPEED

    # Reset ball if missed (NO scoring here)
    if ball.xcor() > 390 or ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx = SPEED if ball.dx < 0 else -SPEED
        ball.dy = SPEED if ball.dy > 0 else -SPEED

    #Paddle B collision (AI)
    if (ball.dx > 0 and 
        330 < ball.xcor() < 360 and 
        paddle_b.ycor()-50 < ball.ycor() < paddle_b.ycor()+50):

        ball.setx(330)
        ball.dx = -SPEED
        ball.dy = SPEED if ball.dy > 0 else -SPEED

        score_b += 1
        pen.clear()
        pen.write(f"Player A: {score_a}  Player B: {score_b}",
                  align="center", font=("Courier", 16, "normal"))

    #Paddle A collision (YOU)
    if (ball.dx < 0 and 
        -360 < ball.xcor() < -330 and 
        paddle_a.ycor()-50 < ball.ycor() < paddle_a.ycor()+50):

        ball.setx(-330)
        ball.dx = SPEED
        ball.dy = SPEED if ball.dy > 0 else -SPEED

        score_a += 1
        pen.clear()
        pen.write(f"Player A: {score_a}  Player B: {score_b}",
                  align="center", font=("Courier", 16, "normal"))