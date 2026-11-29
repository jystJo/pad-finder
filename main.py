from codrone_edu.drone import Drone
import math

drone = Drone()

DRONE_VELOCITY = 125 #measured 125 coordinate-units per second at 50% power

search_field_width = 500
step_size = 50

step_duration = step_size / DRONE_VELOCITY

def calculate_step_repition(search_field_width, step_size):
    x = round(search_field_width / step_size)
    if x % 2 != 0:
        y = x + 1
        return y
    return x

def is_pad_under_drone():
    return drone.get_front_color() == "green"

def move_to_starting_position(step_repition, step_duration):
    drone.turn_right(90)
    for i in range(step_repition//2):
        drone.go(direction="forward", power=50, duration=step_duration)
    drone.turn_right(180)

def fly_search_line(step_repition, step_duration):
    for i in range(step_repition):
        drone.go(direction="forward", power=50, duration=step_duration)
        if is_pad_under_drone():
            return True
    return is_pad_under_drone()

def switch_to_next_line():
    drone.go(direction="forward", power=50, duration=1)
    return is_pad_under_drone()

def main():
    step_repition: int = calculate_step_repition(search_field_width, step_size)
    current_path = 0
    pad_found = False
    drone.takeoff()
    drone.hover(2.5)
    move_to_starting_position(step_repition, step_duration)

    while not pad_found:
        pad_found = fly_search_line(step_repition, step_duration)
        if pad_found:
            break

        if current_path %2 == 0:
            drone.turn_right(90)
            pad_found = switch_to_next_line()
            drone.turn_right(90)
        else:
            drone.turn_left(90)
            pad_found = switch_to_next_line()
            drone.turn_left(90)
        current_path += 1
    
    drone.land()

if __name__ == "__main__":
    main()