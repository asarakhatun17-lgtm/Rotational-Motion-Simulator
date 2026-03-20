import turtle
import math

# 1. Screen Setup (CEO's Dashboard)
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Rotational Motion Simulator - By CEO Asara 🚀")
screen.tracer(0) # Yeh animation ko smooth banata hai

# 2. Creating the Sun ☀️
sun = turtle.Turtle()
sun.shape("circle")
sun.color("yellow")
sun.shapesize(3, 3)

# 3. Creating the Earth 🌍
earth = turtle.Turtle()
earth.shape("circle")
earth.color("cyan")
earth.shapesize(1, 1)
earth.penup()

# 4. Creating the Moon 🌕
moon = turtle.Turtle()
moon.shape("circle")
moon.color("white")
moon.shapesize(0.4, 0.4)
moon.penup()

# --- THE PHYSICS VARIABLES ---
angle_earth = 0
angle_moon = 0

radius_earth = 180  # Sun se distance
radius_moon = 40    # Earth se distance

# Angular Velocity (w) -> Kitni tezi se ghoom rahe hain
omega_earth = 0.01  
omega_moon = 0.05   

# 5. The Infinite Loop (Simulation Running)
while True:
    # Formula: new angle = old angle + angular velocity
    angle_earth += omega_earth
    angle_moon += omega_moon

    # Rotational Kinematics (Parametric Equations for Circle)
    # x = r * cos(θ), y = r * sin(θ)
    earth_x = radius_earth * math.cos(angle_earth)
    earth_y = radius_earth * math.sin(angle_earth)
    earth.goto(earth_x, earth_y)

    # Moon earth ke aaspas ghoomta hai, toh uska center Earth hai!
    moon_x = earth_x + radius_moon * math.cos(angle_moon)
    moon_y = earth_y + radius_moon * math.sin(angle_moon)
    moon.goto(moon_x, moon_y)

    # Screen ko update karte raho
    screen.update()
