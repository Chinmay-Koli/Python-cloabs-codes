#If you travel by plane from one city to another, you have to reach the airport 2 hours before the flight and the plane speed is 400 km per hour.
#If you travel by train, you have to reach the train station 20 min before the train departure time and the train speed is 150 km per hour.
#If you are given a distance between two cities, suggest the mode of travel to reach the destination in the shortest time.

#Enter the distance between the cities: 100
#Output: Train

x= int(input("enter distance between 2 cities"))
print(" ypour distance is",x) 
train_speed=150
plane_speed = 400
plane_time=0 
train_time=0 

 

train_time = x / 150
plane_time =  x / 400

train_time+=20
plane_time+=120

print(plane_time)
print(train_time)

#if x=400 plane take 3 hr
#if x=400 train take 150 = hr   300 =2hr 10 min =25 km train= 2 hr +40 min + 20 = 3 hr
  

if(plane_time<=train_time):
    print("you go by plane ") 

else:
     print("you go by plane")