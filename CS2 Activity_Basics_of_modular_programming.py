MARATHON_DISTANCE = 42.195 

def calculate_time(speed_kmh):
    """
    Calculates how long it takes to finish a marathon
    given a running speed in km/h.
    """
    time_hours = MARATHON_DISTANCE / speed_kmh
    
    hours = int(time_hours)
    minutes = int((time_hours - hours) * 60)

    print(f"At {speed_kmh:.1f} km/h, it takes approximately "
          f"{hours} hours and {minutes} minutes to finish a marathon.")

    return time_hours

user_speed = float(input("Enter your running speed in km/h: "))

calculate_time(user_speed)
#Guide questions:

#1. Purpose of the function:
 #  The calculate_time() function computes how long it will take
 #  a runner to complete a full marathon based on their running
 #  speed using the formula Time = Distance ÷ Speed.

#2. Global and Local Variables:
   #- Global Variable: MARATHON_DISTANCE (used across the whole program)
  # - Local Variable: time_hours (only exists inside calculate_time())

#3. Importance of Variable Scope:
 #  Variable scope prevents accidental changes to variables
   #outside their intended area, making code easier to debug,
 #  safer, and more organized.
