import matplotlib.pyplot as plt
from physics import compute_ball_track
from plotter import generate_plot

GRAVITY = 9.81                               
DURATION = 5 
STEPS = 300
START_SPEED = 25 
START_ANGLE = 65
START_X = 0
START_Y = 0


def main():
    x_values, y_values = compute_ball_track(START_ANGLE, START_SPEED, DURATION, STEPS, GRAVITY)
    generate_plot(x_values,y_values,"guter wurf bei 65°")
    plt.show()


if __name__ == "__main__":
    main()
