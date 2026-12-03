"""Program to draw a fractal tree using Turtles.

Authors:
1. <PARTNER A INSERT YOUR NAME AND USD EMAIL HERE>
2. <PARTNER B INSERT YOUR NAME AND USD EMAIL HERE>
"""
import turtle
import math

CANVAS_SIZE = 700
INITIAL_BRANCH_LENGTH = 300  # Initial branch length

# To Do: Replace the following "placeholder" values (0) to actual values
LENGTH_SCALE = 0.0           # Scale factor for child branch lengths (0 < LENGTH_SCALE < 1)
ANGLE_DELTA = 0              # Change in angle between branches (degrees)
TOTAL_RECURSION_DEPTH = 0    # Total levels of recursion

def draw_fractal_tree(t, branch_length, remaining_levels_of_recursion):
    """Draw recursive fractal tree using turtle movements.

    At the end of the function, the turtle's position and heading are restored to the same as 
    when the function started.

    Args:
        t: The turtle object used for drawing.  The turtle's position and heading are set up to start drawing the current branch. 
        branch_length: The length of the current branch.
        remaining_levels_recursion: Remaining levels of recursion, including the current branch.
    """
   
    # conditional for recursive case
    if True: # To Do: Replace this with a valid condition to check for the recursive case
        # Step 1: Draw the current branch
        pass  # To Do: Replace this with code for step 1

        # Step 2: Draw the left subtree.
        
        # Make sure turtle position and heading and set up for drawing the left subtree.
        pass  # To Do: Replace this with code to change the turtle's heading

        # recursive call to draw the left subtree
        pass  # To Do: Replace this with code to do the recursive call

        # Step 3: Draw the right subtree:

        # Make sure turtle position and heading and set up for drawing the right subtree.
        pass  # To Do: Replace this with code to change the turtle's heading

        # recursive call to draw the right subtree
        pass  # To Do: Replace this with code to do the recursive call

        # Step 4: restore heading and position to what it was at the start of the function.
        pass  # To Do: Replace this with code for step 4.

    # To Do: Handle the base case


def initialize_turtle():
    """Initializes the turtle graphics window and turtle.
    
    Returns:
        tuple:  The Screen object and the Turtle object
    """

    # Initialize the turtle graphics window and turtle.
    screen = turtle.Screen()
    screen.setup(CANVAS_SIZE, CANVAS_SIZE)
    screen.title("Fractal Tree (Turtle) - Solution")

    # Speed up drawing: disable animation and update once at the end
    #screen.tracer(0, 0)

    # Create the turtle
    t = turtle.Turtle()
    #t.hideturtle()
    t.speed(0)

    # Start pointing up from near the bottom
    t.left(90)
    t.penup()
    t.goto(0, -CANVAS_SIZE // 2 + 30)
    t.pendown()

    return screen, t


def main():
    """Initializes the screen/turtle and draws the fractal tree."""
    # Initialize turtle graphics
    screen, t = initialize_turtle()

    # Draw the fractal tree
    draw_fractal_tree(t, INITIAL_BRANCH_LENGTH, TOTAL_RECURSION_DEPTH)

    # finish drawing and show it
    screen.update()
    screen.mainloop()

if __name__ == "__main__":
    main()
