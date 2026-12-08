
fare_per_km = 2
peak_charge = 5
student_discount = 0.10

ENTER  distance
ENTER  time
ENTER  student status
change student status to lowercase

IF  distance <= 0 
    DISPLAY "Invalid distance"

ELSE IF  time < 0 OR time > 23 
    DISPLAY "Invalid time"

ELSE IF  student is not "yes" AND student is not "no" 
    DISPLAY "Invalid data"

ELSE
    CALCULATE  fare = distance * fare_per_km

    IF time >= 15 AND time < 18 
        ADD peak_charge to fare
        DISPLAY "Travel hour is in peak hours"
    ELSE
        DISPLAY "Travel hour is off peak hours"
    END IF

    IF student = "yes" 
        CALCULATE  fare = fare - (fare * student_discount)
        DISPLAY  "Student discount has been applied"
    ELSE
        DISPLAY  "No student discount has been applied"
    END IF

    DISPLAY  total fare
    DISPLAY "Have a safe trip"



