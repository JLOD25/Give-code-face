
fare_per_km = 2
peak_charge = 5
student_discount = 0.10


distance = float(input("Enter distance in kilometres: "))
time = int(input("Enter hour you are travelling (0-23): "))
student = input("Are you a student? : ").lower()


if distance <= 0:
    print("Invalid distance. The distance must be greater than zero.")

elif time < 0 or time > 23:
    print("Invalid time. Enter an hour which is between 0 and 23.")

elif student != "yes" and student != "no":
    print("Invalid response. Enter yes or no.")

else:
  
    fare = distance * fare_per_km

    
    if time >= 15 and time < 18:
        fare = fare + peak_charge
        print("Travel period is in peak hours")
    else:
        print("Travel period is off peak hours")

    
    if student == "yes":
        fare = fare - (fare * student_discount)
        print("Student discount has been applied.")
    else:
        print("No student discount has been applied.")

   
    print("Your total fare is GH₵" + str(fare))
    print("Have a safe trip.")
