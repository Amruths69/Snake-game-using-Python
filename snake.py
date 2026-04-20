import os
os.chdir(os.path.dirname(__file__))



import turtle
import time
import random



delay=0.1

#score
score=0
high_score=0

segments= []


#pen
pen=turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("score:0     Highest score:0",align="center" , font=("Courier",24,"normal"))



wn = turtle.Screen()
wn.title("Big Snake") 
wn.bgpic("bg.gif")
wn.register_shape("head.gif")
wn.register_shape("food.gif")
wn.setup(width=600,height=600)
wn.tracer(0)

#snake
h=turtle.Turtle()
h.speed(0)
h.shape("square")
h.color("#1abc9c")
h.shapesize(stretch_wid=1.2, stretch_len=1.2)
h.penup()
h.goto(0,0)
h.direction="stop"

#food
f=turtle.Turtle()
f.speed(0)
f.shape("circle")
f.color("red","darkred")
f.shapesize(stretch_wid=0.8,stretch_len=0.8)
f.penup()
f.goto(0,100)


def go_up():
    if h.direction !="down":
        h.direction="up" 
def go_down():
    if h.direction !="up":
        h.direction="down" 
def go_left():
    if h.direction !="right":
        h.direction="left" 
def go_right():
    if h.direction !="left":
        h.direction="right" 

def move():
    if h.direction=="up":
        y = h.ycor()
        h.sety(y+20)
    if h.direction=="down":
        y = h.ycor()
        h.sety(y-20)
    if h.direction=="left":
        x = h.xcor()
        h.setx(x-20)
    if h.direction=="right":
        x = h.xcor()
        h.setx(x+20)


#keybpard bindings
wn.listen()
wn.onkeypress(go_up,"w")
wn.onkeypress(go_down,"s")
wn.onkeypress(go_left,"a")
wn.onkeypress(go_right,"d")



#main loop
while True:
    wn.update()
    #collision on border
    if h.xcor()>290 or h.xcor()<-290 or h.ycor()>290 or h.ycor()<-290:
        time.sleep(1)
        h.goto(0,0)
        h.direction="stop"

        #hide seg
        for seg in segments:
            seg.goto(1000,1000)
        
        #clear seg
        segments.clear()

        #reset score
        score=0
        pen.clear()
        pen.write("Score: {}   High Score: {}".format(score,high_score),align="center")
    

    #food collision
    if h.distance(f) < 20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        f.goto(x,y)

        #segment
        ns=turtle.Turtle()
        ns.speed(0)
        ns.shape("square")
        ns.color("#16a085")
        ns.shapesize(stretch_wid=1.0,stretch_len=1.0)
        ns.penup()
        segments.append(ns)
        score+=10

        if score>high_score:
            high_score=score
        pen.clear()
        pen.write("Score: {}   High Score: {}".format(score,high_score),align="center")
    
    #move the end seg first
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y=segments[index-1].ycor()
        segments[index].goto(x,y)
    #move seg 0 to head
    if len(segments)>0:
        x=h.xcor()
        y=h.ycor()
        segments[0].goto(x,y)





    move()

    #check for head collisions
    for seg in segments:
        if seg.distance(h)<20:
            time.sleep(1)
            h.goto(0,0)
            h.direction="stop"
            for seg in segments:
                seg.goto(1000,1000)
            segments.clear()
    time.sleep(delay)




wn.mainloop()