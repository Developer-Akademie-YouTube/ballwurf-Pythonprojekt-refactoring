import numpy as np

DEGtoRAD = np.pi / 180

def compute_ball_track(start_angle = 45, start_speed=10, duration=5, steps=200, gravity=9.81):
    angle = start_angle * DEGtoRAD
    speed_x = start_speed * np.cos(angle)
    speed_y = start_speed * np.sin(angle)                

    time_steps = np.linspace(0,duration,steps) 
    x_values = speed_x * time_steps
    y_values = speed_y * time_steps - 0.5 * gravity * time_steps**2

    y_values = np.maximum(y_values, 0.0)

    return x_values, y_values