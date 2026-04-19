import os
import random


#Import the turtle module
import turtle
turtle.fd(0)
# set the animation speed to the maximum
turtle.speed(0)
#change the baground color
turtle.bgcolor("black")
#hide the default turtle
turtle.ht()
# this saves memory
turtle.setundobuffer(1)
#This speeds up the drawing
turtle.tracer(1)

class Sprite(turtle.Turtle):
    def __init__(self, spriteshape, color, startx, starty):
        turtle.Turtle.__init__(self, shape = spriteshape)
        self.speed(0)
        self.penup()
        self.color(color)
        self.fd(0)
        self.goto(startx, starty)
        self.speed = 1

    def move(self):
        self.fd(self.speed)


class Player(Sprite):
     def __init__(self, spriteshape, color, startx, starty):
        Sprite.__init__(self, spriteshape, color, startx, starty)
        self.speed = 4
        self.lifes = 3

     def turn_left(self):
         self.lt(45)



#Creat my sprites
player = Player("triangle", "white", 0, 0)


#Keyboard bindings
turtle.onkey(player.turn_left, "Left")
turtle.listen()

#Main game loop
while True:
    player.move()
delay = input("Press enter to finish. ")