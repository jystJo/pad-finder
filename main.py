from codrone_edu.drone import Drone

drone = Drone()

desired_color = "green"
DRONE_VELOCITY = 125 #measured 125 coordinate-units per second at 50% power
SEARCH_FIELD_WIDTH = 500
STEP_SIZE = 50
UNIT_OF_LENGTH = "Koordinateneinheiten"

step_duration = STEP_SIZE / DRONE_VELOCITY

def calculate_step_repetition(SEARCH_FIELD_WIDTH, STEP_SIZE):
    x = round(SEARCH_FIELD_WIDTH / STEP_SIZE)
    x = x + (x % 2)
    return x

def is_pad_under_drone():
    return drone.get_front_color() == desired_color

def move_to_starting_position(step_repetition, step_duration):
    drone.turn_right(90)
    for i in range(step_repetition // 2):
        drone.go(direction="forward", power=50, duration=step_duration)
    drone.turn_right(180)

def fly_search_line(step_repetition, step_duration):
    for i in range(step_repetition):
        drone.go(direction="forward", power=50, duration=step_duration)
        if is_pad_under_drone():
            return True
    return is_pad_under_drone()

def switch_to_next_line(step_duration):
    drone.go(direction="forward", power=50, duration=step_duration)
    return is_pad_under_drone()

def measure_side_length():
    steps = 0
    while is_pad_under_drone():
        drone.go(direction="forward", power=50, duration=step_duration)
        steps += 1
    side_length = STEP_SIZE * steps
    return side_length

def move_to_center_of_side(side_length):
    steps_to_go = round(side_length // STEP_SIZE // 2)
    for i in range(steps_to_go):
        drone.go(direction="forward", power=50, duration=step_duration)

def localize_center():
    side_length_a = measure_side_length()
    drone.turn_right(180)
    move_to_center_of_side(side_length_a)
    
    drone.turn_right(90)
    while is_pad_under_drone():
        drone.go(direction="forward", power=50, duration=step_duration)
    drone.turn_right(180)
    
    side_length_b = measure_side_length()
    drone.turn_right(180)
    move_to_center_of_side(side_length_b)

    return side_length_a, side_length_b

def main():
    print("Initialize Variables")
    step_repetition: int = calculate_step_repetition(SEARCH_FIELD_WIDTH, STEP_SIZE)
    current_path = 0
    pad_found = False
    drone.takeoff()
    drone.hover(2.5)
    print("Moving to starting position")
    move_to_starting_position(step_repetition, step_duration)
    print("Start searching")

    while not pad_found:
        pad_found = fly_search_line(step_repetition, step_duration)
        if pad_found:
            break

        if current_path %2 == 0:
            drone.turn_right(90)
            pad_found = switch_to_next_line(step_duration)
            drone.turn_right(90)
        else:
            drone.turn_left(90)
            pad_found = switch_to_next_line(step_duration)
            drone.turn_left(90)
        current_path += 1

    if pad_found:
        print("Pad found")
        side_length_a, side_length_b = localize_center()
        print(f"{side_length_a} {UNIT_OF_LENGTH}")
        print(f"{side_length_b} {UNIT_OF_LENGTH}")
    drone.land()
    print("Drone successfully landed")

if __name__ == "__main__":
    main()