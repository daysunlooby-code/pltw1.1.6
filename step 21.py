# CODE TO ADD
#   a116_buggy_image.py
import turtle as trtl
# instead of a descriptive name of the turtle such as painter,
# a less useful variable name x is used
painter = trtl.Turtle()
painter.pensize(40)
painter.circle(20)
legs = 8
leg_length = 120
leg_angle = 360 / legs
painter.pensize(5)
n = 0
while (n < legs):
  painter.goto(0,20)
  painter.setheading(leg_angle*n)
  painter.forward(leg_length)
  n = n + 1
painter.hideturtle()
wn = trtl.Screen()
wn.mainloop()
