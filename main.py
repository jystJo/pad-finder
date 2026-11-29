from codrone_edu.drone import Drone

drone = Drone()

def is_pad_under_drone():
    return drone.get_front_color() == "green"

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

    while not pad_found:
        if current_path %2 == 0:
            pad_found = fly_search_line()
            if pad_found:
                break
            drone.turn_right(90)
            pad_found = switch_to_next_line()
            drone.turn_right(90)
        else:
                    pad_found = fly_search_line()
                    if pad_found:
                        break
                    drone.turn_left(90)
                    pad_found = switch_to_next_line()
                    drone.turn_left(90)
        current_path += 1
    
    drone.land()

if __name__ == "__main__":
    main()