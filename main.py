from codrone_edu.drone import Drone

drone = Drone()

def is_pad_under_drone():
    return drone.get_front_color == "green"

def main():
    pad_found = False
    drone.takeoff()
    drone.hover(2.5)

    while not pad_found:
        drone.go(direction="forward", power=50, duration=1)
        pad_found = is_pad_under_drone()
    
    drone.land()

if __name__ == "__main__":
    main()