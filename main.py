from codrone_edu.drone import Drone

drone = Drone()

def is_pad_under_drone():
    return drone.get_front_color() == "green"

def move_to_starting_position():
    drone.turn_right(90)
    for i in range(3):
        drone.go(direction="forward", power=50, duration=1)
    drone.turn_degree(180)

def fly_search_line():
    for i in range(6):
        drone.go(direction="forward", power=50, duration=1)
        if is_pad_under_drone():
            return True
    return is_pad_under_drone()

def switch_to_next_line():
    drone.go(direction="forward", power=50, duration=1)
    return is_pad_under_drone()

def main():
    current_path = 0
    pad_found = False
    drone.takeoff()
    drone.hover(2.5)
    move_to_starting_position()

    while not pad_found:
        pad_found = fly_search_line()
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