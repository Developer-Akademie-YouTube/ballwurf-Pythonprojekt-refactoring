import matplotlib.pyplot as plt

def generate_plot(x_values, y_values, label):
    line, = plt.plot(x_values, y_values,
                     label=label or "Flugbahn",
                     color="red",
                     linewidth=5)
    ax = line.axes
    fig = ax.figure
    ax.set_xlabel("Entfernung (m)")
    ax.set_ylabel("Höhe (m)")
    ax.set_title("Ziemlich cooler Graph!")
    if label:
        ax.legend()
    return fig, ax
