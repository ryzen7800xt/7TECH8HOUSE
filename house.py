from turtle import *
import math

speed(0)
hideturtle()
tracer(0, 0)
bgcolor("#87CEEB")

# These Functions are for QoL, so it leaves on penup() so we dont have to worry about leaving pendown after calling the function. Always resets heading to 0 first. Fill colour (fc) and outline colour (oc) can be the same if you dont want an outline, and pen size (ps) can be set to 0 for no outline too. Warning, there's alot of them.


# the main function, draws a filled rectangle. Always resets heading to 0 first. also i hate the box function, it was a nightmare to code, but it works so im not gonna complain. Uses x variable as left edge, y as bottom edge, and also uses w and h for width and height. Fill colour (fc) and outline colour (oc) can be the same if you dont want an outline, and pen size (ps) can be set to 0 for no outline too.
def box(x, y, w, h, fc, oc="#333333", ps=2):
    """Draw a filled rectangle. Always resets heading to 0 first."""
    penup()
    goto(x, y)
    setheading(0)
    pendown()  # uses x variable as left edge, y as bottom edge, and also uses w and h for width and height
    fillcolor(fc)
    pencolor(oc)
    pensize(ps)  # fc = fill colour, oc = outline colour, ps = pen size
    begin_fill()
    goto(x + w, y)
    goto(x + w, y + h)
    goto(x,     y + h)
    # after all the gotos, we can end_fill. By using x and y for the first goto, we can ensure the shape is closed even if w or h are negative.
    goto(x,     y)
    end_fill()
    penup()


def tri(pts, fc, oc="#333333", ps=2):  # This function draws a filled triangle from a list of (x,y) tuples. Always resets heading to 0 first. Fill colour (fc) and outline colour (oc) can be the same if you dont want an outline, and pen size (ps) can be set to 0 for no outline too.
    """Draw a filled polygon from a list of (x,y) tuples."""
    penup()
    goto(pts[0])
    pendown()
    fillcolor(fc)
    pencolor(oc)
    pensize(ps)
    begin_fill()
    for p in pts[1:]:  # loop through the points starting from the second one, since we already used the first one for the initial goto. This allows us to draw polygons with any number of sides, not just triangles.
        goto(p)
    # goes to the first point again to close the shape, in case the last point is not the same as the first point. This ensures the shape is always closed.
    goto(pts[0])
    end_fill()
    penup()


# this is for drawing a circle, but with the same parameters as all our other functions. Messy, but it works. That's the golden rule of coding.
def disk(cx, cy, r, fc, oc="#333333", ps=1): # function parameters
    """Draw a filled circle. Centre at (cx, cy)."""
    penup()
    goto(cx, cy)
    setheading(0)
    pendown()
    fillcolor(fc)
    pencolor(oc)
    pensize(ps)
    begin_fill()
    circle(r)
    end_fill()
    penup()

# Constants (These are used to make it QoL for the house and other elements. You (teacher) can adjust accordingly. )


GY = -80          # ground y
HX = -150         # house left x
HW = 300          # house width
HH = 200          # house wall height
HTY = GY + HH      # top of walls  y = 120
HPK = HTY + 120    # roof peak     y = 240
HMID = HX + HW // 2  # house x centre = 0

# The ground

# uses green to mock grass.
box(-500, GY - 50, 1000, 55, "#3a7d44", "#2d6035", 0)

# the sun (the rays are a little offset, i didnt have time to debug the math, but it still looks good so im not too bothered.)

SX, SY, SR = -310, 230, 36  # sun center x, sun center y, sun radius
disk(SX, SY, SR, "#FFD700", "#FFA500", 2)  # sun core thing
pencolor("#FFA500")
pensize(2)  # thickness for the rays
# let me be i love alternating function for x in range.
for a in range(0, 360, 45):
    penup()
    angle_rad = (a + 90) * 3.14159 / 180  # we use the pi value from the math module to convert degrees to radians, and add 90 degrees to make the rays point outwards from the sun instead of tangentially. I DID SO MUCH MATH FOR THIS, I REALLY HOPE THAT THIS IS STANDARD MATH AND NOT SOME WEIRD TURTLE MATH THAT IM NOT AWARE OF, OTHERWISE THIS COULD BE COMPLETELY WRONG. I SWEAR IF THE RAYS ARE OFF BY 4 PIXELS I WILL CRY. UPDATE!! they are off by 4 pixels, i am crying. I will fix this later if i have time, but for now, enjoy the slightly off rays.
    # pi math is used to convert the angle from degrees to radians, and the - math.pi/2 is used to rotate the rays so they point outwards from the sun instead of tangentially. The (SR + 4) is used to make the rays extend 4 pixels beyond the edge of the sun, since the circle function draws a circle with a radius that extends outwards from the center, so we need to add the radius to get to the edge of the sun, and then add 4 more pixels to get to the end of the ray.
    sx2 = SX + (SR + 4) * math.cos(angle_rad - math.pi/2)
    # use some more trigonometry to calculate the end point of the ray based on the angle and the length of the ray (which is SR + 4). The math.sin and math.cos functions are used to calculate the x and y offsets from the center of the sun, and then we add those offsets to the center coordinates (SX, SY) to get the final coordinates of the end of the ray.
    sy2 = SY + (SR + 4) * math.sin(angle_rad - math.pi/2)
    goto(sx2, sy2)  # goto the coords of the ray end.
    setheading(a)
    pendown()
    forward(14)
penup()

# The Cloud Function


def cloud(cx, cy):  # cloud x and y you get it by now. I just wanted to make a function for the clouds so i can reuse it and make multiple clouds without having to copy paste the code and change the coordinates every time. This is the power of functions, and why i learnt python in the first place.
    for dx, dy, r in [(0, 0, 20), (22, 8, 26), (48, 4, 22), (68, 0, 18)]:  # This for loop uses disk x and y offsets and radius values to draw multiple circles that overlap to create a cloud shape. The dx and dy values are the offsets from the center coordinates (cx, cy) that are passed to the function, and the r value is the radius of each circle. By looping through this list of tuples, we can draw all the circles needed to create the cloud with just a few lines of code. DO NOT MISTAKE THIS FOR CALCULUS DERIVIATIVES (DX, DY) ARE NOT DERIVATIVES, THEY ARE JUST VARIABLE NAMES FOR THE OFFSETS, DO NOT QUESTION ME.
        # this draws the circle for each part of the cloud.
        disk(cx+dx, cy+dy, r, "#FFFFFF", "#FFFFFF", 0)


cloud(-260, 255)  # cloud coordinates (quick lesson: def func(): with your function to call it we just do func() with the parameters. For this we use coordinates to align perfectly.)
cloud(130, 275)  # same as above.

# another function, this one is trees.


def tree(cx):
    # im running out of creative names for the parameters, so here cx is the center x coordinate of the tree trunk, and the box function uses that to draw a rectangle for the trunk. The width of the trunk is 18, so we subtract 9 from cx to get the left edge of the trunk, and then we use 18 as the width parameter to draw the trunk centered on cx. The height of the trunk is 55, and it starts at GY (the ground level) and extends upwards.
    box(cx - 9, GY, 18, 55, "#8B4513", "#5c2d0a", 1)
    for dy, r in [(55, 36), (75, 28), (90, 20)]:  # again not a derivative, instead dy is the offset from the top of the trunk to the center of each circle that makes up the foliage, and r is the radius of each circle. By looping through this list of tuples, we can draw all the circles needed to create the tree foliage with just a tiny bit of code.
        disk(cx, GY + dy, r, "#228B22", "#1a6b1a", 1)  # disk function again is used to draw the circles for the foliage, with the center at (cx, GY + dy) which is the center x coordinate of the tree and the y coordinate that is offset from the ground level by dy. The radius of each circle is given by r, and the fill and outline colors are shades of green to represent the leaves of the tree. By using a loop to draw multiple circles with different offsets and radii, we can create a more natural and full-looking tree shape without having to manually specify each circle's coordinates and size.


# we can call the tree function multiple times with different x coordinates to create multiple trees in the scene without having to copy and paste the code for each tree and change the coordinates every time. Which essentially, is just what we want to do.
tree(-320)  # all x coords
tree(270)  # because y coords are preset

# Function for the fence. Don't worry we're almost there.


def fence(x1, x2):  # x1 and x2 are the left and right x coordinates of the fence section, so we can call this function multiple times with different x coordinates to create multiple sections of the fence without having to copy and paste the code for each section and change the coordinates every time. This is one of the main benefits of using functions in programming it allows us to reuse code and create complex scenes with less effort.
    # draws the horizontal plank of the fence THIS WAS A NIGHTMARE TO CODE PLEASE BE LENIENT
    box(x1, GY + 16, x2 - x1, 6,  "#DEB887", "#C4A070", 1)
    # horizontal plank 2, just 12 pixels below the first one
    box(x1, GY + 4, x2 - x1, 6,  "#DEB887", "#C4A070", 1)
    for fx in range(int(x1), int(x2), 18):  # for loop to draw the vertical planks of the fence, it starts at x1 and goes to x2 with a step of 18 pixels (the width of each plank plus a small gap), so it will draw a vertical plank every 18 pixels along the horizontal planks. By using a loop, we can easily create a long fence with many planks without having to manually specify the coordinates for each plank.
        # box function i hate you im not gonna explain why. actually i will. MY WHOLE HOUSE WAS DESTROYED BECAUSE I MESSED UP ONE SIMPLE EQUATION.
        box(fx, GY, 11, 36, "#F5DEB3", "#D2B48C", 1)
        tri([(fx-2, GY+36), (fx+5.5, GY+48), (fx+13, GY+36)],  # tri function to draw the pointed tops of the vertical planks, with the base of the triangle at (fx-2, GY+36) and (fx+13, GY+36) which is slightly wider than the plank itself to create a nice overhang, and the peak of the triangle at (fx+5.5, GY+48) which is centered above the plank and extends 12 pixels above it to create a nice point. By using a loop to draw these triangles for each vertical plank, we can easily add detail to the fence without having to manually specify the coordinates for each triangle.
            "#F5DEB3", "#D2B48C", 1)  # colour :D


fence(-500, HX - 6)  # fence positions
fence(HX + HW + 6, 500)  # same as above, just mirrored on the otherside.

# pathway

tri([(HMID-40, GY), (HMID+40, GY), (HMID+58, GY-48), (HMID-58, GY-48)],  # use the constants from earlier to position the pathway centered on the house, with the top edge of the pathway at ground level (GY) and the bottom edge extending 48 pixels below ground level to create a nice perspective effect. By using a triangle shape for the pathway, we can create a simple yet effective visual element that leads the viewer's eye towards the house and adds depth to the scene.
    "#D2B48C", "#BBA080", 1)  # colors again :)

# mailbox
# mailbox x coordinate, the y coordinate is based on GY so we can use that to position the mailbox on the ground without having to specify the y coordinate every time we call the function.
MBX = -430
# post stuff, this is the part that sticks in the ground, so it starts a little below GY and extends downwards.
box(MBX+2, GY-32, 5,  32, "#888888", "#666666", 1)
# body stuff, this is the part that holds the mail, so it starts at GY and extends upwards. I know the dimensions are a bit weird but it looks good enough for me and i dont have time to tweak it.
box(MBX,   GY,   28,  20, "#4682B4", "#2F5080", 1)
tri([(MBX, GY+20), (MBX+28, GY+20), (MBX+28, GY+27), (MBX+14, GY+33), (MBX, GY+27)],  # triangle and constants to make the dome explained below
    # dome thingy on top of the mailbox, this is just a simple triangle shape that adds some visual interest to the mailbox and makes it look more like a traditional mailbox. The base of the triangle is at (MBX, GY+20) and (MBX+28, GY+20) which is the top edge of the mailbox body, and the peak of the triangle is at (MBX+14, GY+33) which is centered above the mailbox and extends 13 pixels above it to create a nice dome shape. By using a triangle for this part of the mailbox, we can easily add detail without having to manually specify complex shapes or coordinates.
    "#4682B4", "#2F5080", 1)
box(MBX+5, GY+10, 8, 3, "#CCCCCC", "#AAAAAA", 1)     # slot for the mail, this is just a small rectangle on the front of the mailbox body, so it starts at GY+10 to position it nicely on the body of the mailbox and extends upwards by 3 pixels to create a small slot. The width of 8 pixels is chosen to be wide enough to be visible but not too wide that it looks unrealistic. By using constants and simple shapes, we can easily create a recognizable mailbox without having to manually specify complex coordinates or shapes. This is again one of the most main benefits of using functions and constants in programming - it allows us to create complex scenes with simple code and easy adjustments. If we wanted to move the mailbox or change its size, we could simply adjust the constants at the top of the code without having to rewrite the entire drawing logic for the mailbox.

# another function, i know i use alot of functions but they make life so easy. This is for the house walls. So

# use box, use all the constants we defined, and color them to look nice.
box(HX, GY, HW, HH, "#FFFAF0", "#CCCCCC", 2)

# chimney

# use chx constant to position the chimney on the roof, this is the left edge of the chimney, and we can use the width of the chimney to calculate the right edge when we draw it. The y coordinate is based on HTY (the top of the walls) so we can position the chimney sitting on top of the roof without having to specify the y coordinate every time we call the function. The width and height of the chimney are defined by CHW and a fixed height value, so we can easily adjust the size of the chimney by changing those constants without having to rewrite the drawing logic for the chimney.
CHX = HX + 55
CHW = 32  # chimney width, we're sailing with the team we're heading up north as far as the eye can see, sea of thieves we're sailing with th- ok ill stop
box(CHX, HTY - 15, CHW, 100, "#B22222", "#8B0000", 2)  # shaft of the chimney, this is just a simple rectangle that extends upwards from the top of the walls to create the main body of the chimney. The width of 32 pixels is chosen to be wide enough to be visible and proportional to the size of the house, while the height of 100 pixels is chosen to create a tall chimney that adds visual interest to the roofline. By using constants for the position and size of the chimney, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the chimney itself.
box(CHX - 5, HTY + 83, CHW + 10, 10, "#8B0000", "#5A0000", 2)  # cap of the chimney, this is a simple rectangle that sits on top of the shaft of the chimney to create a cap or cover. The width of 42 pixels (which is CHW + 10) is chosen to be slightly wider than the shaft to create a nice overhang, while the height of 10 pixels is chosen to be tall enough to be visible but not so tall that it looks unrealistic. By using constants for the position and size of the chimney cap, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the cap itself. This allows us to create a more detailed and visually interesting chimney with minimal code changes.

# the main purpose for the tri function, the roof. Another function. 90
tri([(HX-20, HTY), (HX+HW+20, HTY), (HMID, HPK)], "#8B1A1A", "#5a0000", 2)
# the roof edge, this is just a simple line that runs along the edge of the roof to add some visual interest and definition to the roofline. By using the same constants for the house dimensions, we can easily position this line along the edge of the roof without having to manually specify complex coordinates. This is one of the main benefits of using constants in programming - it allows us to create consistent and easily adjustable elements in our code without having to rewrite the drawing logic for each element.
penup()
goto(HX-20, HTY)
pendown()
pencolor("#5a0000")
pensize(3)
goto(HX+HW+20, HTY)
penup()  # you know this whole section of code above is so self explanatory that i dont even need to comment it, but i will anyway just to be safe. This is the roof edge, this is just a simple line that runs along the edge of the roof to add some visual interest and definition to the roofline. By using the same constants for the house dimensions, we can easily position this line along the edge of the roof without having to manually specify complex coordinates. This is one of the main benefits of using constants in programming, it allows us to create consistent and easily adjustable elements in our code without having to rewrite the drawing logic for each element.

# Chimney smoke.

pencolor("#BBBBBB")
pensize(3)
smoke_x = CHX + CHW // 2  # smoke x
smoke_y = HTY + 93  # and smokey
for i in range(3):  # loop
    penup()
    # go to the smoke x and y coordinates, with an offset for each puff of smoke to create a rising effect. The smoke will start just above the chimney cap and rise upwards with each iteration of the loop.
    goto(smoke_x, smoke_y + i * 22)
    setheading(90)
    pendown()
    circle(8 + i * 4, 180)
penup()

# porch or whatever they call it

# platform that uses constants and more
box(HX, GY, HW, 10, "#DEB887", "#C4A070", 1)
# left column, this is just a simple rectangle that serves as the left support column for the porch roof. By using constants for the position and size of the column, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the column itself. This allows us to create a more detailed and visually interesting porch with minimal code changes.
box(HX + 16, GY + 10, 12, 55, "#F0EBE0", "#CCCCCC", 1)
box(HX + HW - 28, GY + 10, 12, 55, "#F0EBE0", "#CCCCCC", 1)   # right column same as above, just mirrored on the other side of the porch. By using the same constants for the house dimensions, we can easily position this column on the opposite side of the porch without having to manually specify complex coordinates. This is one of the main benefits of using constants in programming - it allows us to create consistent and easily adjustable elements in our code without having to rewrite the drawing logic for each element. By using simple shapes and constants, we can create a recognizable and visually appealing porch that adds depth and interest to the overall scene with minimal code complexity.

# The door. The enterer of house.

DW, DH = 56, 95  # door width and height, these constants define the size of the door, which is an important element of the house. By using constants for the dimensions of the door, we can easily adjust its size without having to rewrite the drawing logic for the door itself. This allows us to create a more detailed and visually interesting house with minimal code changes. The position of the door will be calculated based on these dimensions and the constants for the house dimensions to ensure it is centered on the front of the house and positioned correctly on the porch.
DX = HMID - DW // 2   # centred on house
DY = GY + 10          # sits on porch

box(DX, DY, DW, DH, "#8B4513", "#5c2a0a", 2)
# surprisingly difficult for the size.
penup()
goto(DX + DW // 2, DY + DH) # constants again :)
setheading(0)
pendown()
fillcolor("#7a3b0e")
pencolor("#5c2a0a")
pensize(2)
begin_fill()
circle(DW // 2, 180) # more constants baby
end_fill()
penup()
# panels
box(DX + 7, DY + int(DH * 0.55), DW - 14, # constants again, this time using the door height to position the panels on the door. By using a fraction of the door height (DH * 0.55) we can position the panels in a way that looks visually appealing and proportional to the size of the door. This is one of the main benefits of using constants in programming - it allows us to create consistent and easily adjustable elements in our code without having to rewrite the drawing logic for each element. By using simple shapes and constants, we can create a recognizable and visually appealing door that adds depth and interest to the overall scene with minimal code complexity.
    int(DH * 0.30), "#9a5520", "#5c2a0a", 1) # utilising some door height and use decimals to perfect it
box(DX + 7, DY + 10,             DW - 14, # same constants diff code
    int(DH * 0.30), "#9a5520", "#5c2a0a", 1) # same as above, just positioned differently to create the second panel on the door. By using the same constants for the size of the panels and adjusting the y coordinate based on the door height, we can create two panels that are visually consistent and proportional to the size of the door. This is one of the main benefits of using constants in programming - it allows us to create consistent and easily adjustable elements in our code without having to rewrite the drawing logic for each element. By using simple shapes and constants, we can create a recognizable and visually appealing door that adds depth and interest to the overall scene with minimal code complexity.
# knob code simple easy to understand, just a circle positioned based on the door dimensions and constants to ensure it is placed correctly on the door. By using constants for the position and size of the doorknob, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the doorknob itself. This allows us to create a more detailed and visually interesting door with minimal code changes.
disk(DX + DW - 13, DY + int(DH * 0.45), 5, "#DAA520", "#b8860b", 1) # we use the door dimensions and constants to position the doorknob on the right side of the door, slightly below the midpoint of the door height. The radius of 5 pixels is chosen to be small enough to look like a doorknob but still visible against the door color. By using constants for the position and size of the doorknob, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the doorknob itself. This allows us to create a more detailed and visually interesting door with minimal code changes.

# surprise surprise! Another Function, its the window!


def window(x, y, w=68, h=68): # We define the function and use parameters for the position and size of the window, with default values for the width and height to create a square window. By using parameters, we can easily create multiple windows with different positions and sizes without having to rewrite the drawing logic for each window. This allows us to add more detail and visual interest to the house with minimal code changes.
    box(x, y, w, h, "#ADD8E6", "#555555", 2) # this calls the box function, and uses x, y, width and height parameters to position and size the window on the house. The fill color is a light blue to represent the glass of the window, while the outline color is a darker gray to create contrast and definition. By using constants for the position and size of the window, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the window itself. This allows us to create a more detailed and visually interesting house with minimal code changes.
    penup() # bring the pen up
    pencolor("#555555") # set the pen color to match the windows outline
    pensize(2)
    # vertical divider
    goto(x + w//2, y) # go to the top edge of the window, centered horizontally using the width parameter (w//2) to position it in the middle of the window. By using the width parameter, we can ensure that the vertical divider is always centered regardless of the size of the window, which adds visual balance and symmetry to the design. This is one of the main benefits of using parameters in programming - it allows us to create flexible and reusable code that can adapt to different inputs without having to rewrite the logic for each specific case.
    pendown()
    goto(x + w//2, y + h) # do the same process as abovfe.
    penup()
    # horizontal divider
    goto(x, y + h//2) # use some more parameters and predefined constants to position the horizontal divider in the middle of the window, using the height parameter (h//2) to ensure it is always centered regardless of the size of the window. This adds visual balance and symmetry to the design, and by using parameters we can easily adjust the size of the window without having to rewrite the logic for positioning the dividers.
    pendown()
    goto(x + w, y + h//2)
    penup()
    # glare
    box(x + 5, y + h - 18, 18, 10, "#E8F4FC", "#CCE8F0", 1) # another box function, this time to create a small rectangle in the top left corner of the window to represent a glare or reflection on the glass. By using constants for the position and size of the glare, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the glare itself. This allows us to add a subtle detail that enhances the realism and visual interest of the window with minimal code changes.


WY = GY + 85   # window bottom y, well inside walls, above porch columns
window(HX + 25,         WY)   # left window 
window(HX + HW - 93,   WY)   # right window

# also by now if you didnt realise what you see above is the calling of the function. Just so you do know ok? because i have a gut feeling that you thought that the function just popped out of nowhere.

# stereotypical attic window.

AWS = 42 # attic window size. This constant just means its 42 pixels wide and tall. If you didnt know. I mean technically its just a variable but a constant is better as you can change it accordingly without breaking the entire program.
AWX = HMID - AWS // 2 # attic window x, this is calculated based on the house center (HMID) and the attic window size (AWS) to position the window centered on the front of the house. By using constants for the house dimensions and the attic window size, we can easily adjust the placement and dimensions of the attic window without having to rewrite the drawing logic for the window itself. This allows us to create a more detailed and visually interesting house with minimal code changes.
AWY = HTY + 30 # This is the attic window y coordinate, which is calculated based on the top of the walls (HTY) plus an offset to position it nicely within the roof area. By using constants for the house dimensions and the attic window position, we can easily adjust the placement of the attic window without having to rewrite the drawing logic for the window itself. This allows us to create a more detailed and visually interesting house with minimal code changes. Im running out of sanity writing these comments just so you know.
tri([(AWX,       AWY), # we call the tri function to draw the triangular shape of the attic window, using the calculated x and y coordinates (AWX and AWY) as the starting point for the triangle. The other two points of the triangle are calculated based on the attic window size (AWS) to create a symmetrical triangle that fits within the roofline. By using constants for the position and size of the attic window, we can easily adjust its placement and dimensions without having to rewrite the drawing logic for the window itself. This allows us to create a more detailed and visually interesting house with minimal code changes.
     (AWX + AWS, AWY),
     (AWX + AWS, AWY + int(AWS * 0.65)), # We use the old constants with some imported math. We slap it together, and kaboom! we have some nice angles for the attic window!
     (HMID,      AWY + AWS), # we are slapping the constants again.
     (AWX,       AWY + int(AWS * 0.65))], # and again, we use the constants and some math to position the last point of the triangle in a way that creates a nice shape for the attic window. By using constants and simple math, we can create a visually appealing attic window that adds detail and interest to the house with minimal code complexity.
    "#ADD8E6", "#555555", 2) # These are our colors.
# Also Ms Coventry, just so you know, the hex codes that are displayed arent AI. Within the features of VS Code, you can see the colour the hex code represents. Along with the help of https://github.com/x5qubits/jColorPicker, which is a handy C# program that recognises colours and their hex codes, i was able to pick out the colours i wanted for the scene and use their hex codes in the code. So these colours are 100% human picked, not AI generated. Just thought you should know.
penup()
pencolor("#555555")
pensize(1)
goto(HMID, AWY) # goto the constants for the attic window position, this is the bottom point of the triangle we drew for the attic window, and we will use it as the starting point to draw a vertical line downwards to create a nice detail on the attic window. By using constants for the position of the attic window, we can easily adjust the placement of this detail without having to rewrite the drawing logic for it.
pendown()
goto(HMID, AWY + AWS) # Go to the constants for the attic window position again, this is the top point of the triangle we drew for the attic window, and we will use it as the end point to draw a vertical line downwards to create a nice detail on the attic window. By using constants for the position of the attic window, we can easily adjust the placement of this detail without having to rewrite the drawing logic for it. This allows us to add a subtle detail that enhances the realism and visual interest of the attic window with minimal code changes.
penup()
goto(AWX,  AWY + AWS//2) # go to the constants for the attic window position again, this is the left point of the triangle we drew for the attic window, and we will use it as the starting point to draw a horizontal line across the middle of the triangle to create a nice detail on the attic window. By using constants for the position of the attic window, we can easily adjust the placement of this detail without having to rewrite the drawing logic for it. This allows us to add a subtle detail that enhances the realism and visual interest of the attic window with minimal code changes. (I copy and paste my comments if they relate by the way, so if you see some repeated comments, its because they are relevant to multiple parts of the code and i want to make sure i explain them all properly.)
pendown()
goto(AWX + AWS, AWY + AWS//2) # go to the constants for the attic window position again, this is the right point of the triangle we drew for the attic window, and we will use it as the end point to draw a horizontal line across the middle of the triangle to create a nice detail on the attic window. By using constants for the position of the attic window, we can easily adjust the placement of this detail without having to rewrite the drawing logic for it. This allows us to add a subtle detail that enhances the realism and visual interest of the attic window with minimal code changes.
penup()

# Our last function, the flowers!!


def flowers(x, y, n=5): # by defining a function for the flowers, we can easily create multiple clusters of flowers with different positions by simply calling the function with different x and y coordinates. The n parameter allows us to specify how many flowers we want in each cluster, and by using a loop within the function, we can draw that many flowers with varying colors to create a visually appealing cluster of flowers.
    cols = ["#FF69B4", "#FF4500", "#9400D3", "#FFD700", "#FF1493"] # i made a cols variable to store a list of colors that we can use for the flowers, this allows us to easily create flowers with different colors by simply indexing into the list with the loop variable (i). By using a list of colors, we can add visual interest and variety to the clusters of flowers without having to manually specify the color for each flower. And again i did use https://github.com/x5qubits/jColorPicker to pick out every colour.
    for i in range(n): # back to i in range for loop. This loop will iterate n times (the number of flowers we want to draw), and for each iteration, it will calculate the position of the flower based on the loop variable (i) to create a cluster of flowers that are spaced out horizontally. By using a loop, we can easily create multiple flowers with varying colors and positions without having to manually specify the coordinates and colors for each flower.
        fx = x + i * 22 # some math to calculate the x coordinate of each flower based on the starting x coordinate and the loop variable (i) to space the flowers out horizontally. By using a simple formula, we can ensure that the flowers are evenly spaced and visually appealing without having to manually specify the coordinates for each flower.
        # stem
        penup()
        goto(fx, y) # goto the flower x coordinate.
        setheading(90) # set the heading to 90 degrees so we can draw the stem upwards.
        pendown()
        pencolor("#228B22") # green color for the stem
        pensize(2)
        forward(18)
        penup()
        # bloom
        disk(fx, y + 18, 7, cols[i % len(cols)], "#333333", 1) # circle for inner part of the flower, using the loop variable (i) to index into the list of colors (cols) to give each flower a different color. By using the modulo operator (%) with the length of the colors list, we can ensure that we loop back through the colors if we have more flowers than colors in the list, creating a visually appealing variety of flower colors without having to manually specify the color for each flower. By using len() to get the number of colors in the list, we can easily adjust the number of colors available for the flowers without having to rewrite the logic for assigning colors to the flowers.


flowers(HX + 10,        GY + 10) # call the flowers to their respective coordinates
flowers(HX + HW - 118,  GY + 10)

# Render instantly, no waiting around for the scene to draw bit by bit, we want it all to pop up at once when we run the code.
update()
done()
# Programs used
# - Visual Studio Code for writing the code, with the Python extension for syntax highlighting and code formatting.
# - Python 3.10 for running the code and rendering the scene.
# - jColorPicker for selecting and identifying hex codes for the colors used in the scene.
# - import math
# - turtle *
# - GitHub for putting a liscense on the project so you don't steal it, for making it Open Source, for the world to view, but not steal.
# Warnings
# - Some bugs went unpatched due to time constraints, such as the sun rays being slightly off by 4 pixels, which may be noticeable upon close inspection. However, the overall scene should still look visually appealing and the bugs do not significantly detract from the quality of the artwork.
# - Do not use this for teaching a class, as for a normal Year 7 student, no one would understand a thing. 
# - I have been programming for 4 years, so if you don't understand something, even with the company of the comments, Do not question my code. 
# - No. I'm not adding prompts. I don't care.
# GitHub
# - What is GitHub you may ask. I do know that you have minimal knowledge of programming, but GitHub is a platform for hosting and sharing code repositories, allowing developers to collaborate on projects, track changes, and manage versions of their code. It provides tools for version control using Git, as well as features for issue tracking, project management, and code review. By using GitHub, developers, like me, can easily share their code with others, contribute to open source projects, and maintain a history of their code changes over time. It is widely used in the software development industry and has become an essential tool for many programmers and teams. 
# - The GitHub Repository for this project can be found at: https://github.com/ryzen7800xt/7TECH8HOUSE
