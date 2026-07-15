print ("===========================")
print ("Welcome into custom ride builder")
print ("===========================")

print ("Step 1: Pick your vehicle")
print ("1=Bike")
print ("2-Car")

choice=int(input("Enter 1 or 2:")) 

if choice==1:
    print ("Step 2: Choose your bike type")
    print ("1=Scooty")
    print ("2=Mountain bike")
    bike_type=int(input("Enter 1 or 2:"))
    if bike_type==1:
        print ("You picked = scooty")
        print ("Top speed=40km")
        print ("Best for city routes")
    elif bike_type==2:
        print ("You picked = Mountain bike")
        print ("Top speed = 20km")
        print ("Best for offroading")
    else:
        print ("Invalid, please choose only 1 or 2")
elif choice==2:
    print ("Step 2: Choose your car type")
    print ("1=Sedan")
    print ("2=SUV")
    car_type=int(input("Enter 1 or 2:"))
    if car_type==1:
        print ("You picked = Sedan")
        print ("Amount of seats = 5")
        print ("Best for family trip")
    elif car_type==2:
        print ("You picked = SUV")
        print ("Amount of seats = 7")
        print ("Best for offroading")
    else:
        print ("Invalid, please pick only 1 or 2")
else:
    print ("Invalid choice, please enter 1 for bike or 2 for car.")
print ("=================================")
print ("Enjoy your custom ride")
print ("Enjoy your journey")
print ("=================================")