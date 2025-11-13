from turtle import *
import turtle

# Get the screen object
screen = turtle.Screen()

# Set the background color using a color name (e.g., "blue", "orange", "black")
screen.bgcolor("lightblue")

# Alternatively, set the background color using an RGB tuple (e.g., (255, 0, 0) for red)
# screen.bgcolor((0.5, 0.8, 0.6)) # Example for a shade of green

# You can also set the title of the window
screen.title("My Turtle Graphics Window")

# Create a turtle object (optional, for drawing)
my_turtle = turtle.Turtle()
my_turtle.forward(100)

# Keep the window open until closed manually
turtle.done()

