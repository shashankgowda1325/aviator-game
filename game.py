import time

def game_animation(crash_point):

    multiplier = 1.00

    history = []

    while multiplier < crash_point:

        history.append(round(multiplier, 2))

        multiplier += 0.03

        time.sleep(0.05)

    return history