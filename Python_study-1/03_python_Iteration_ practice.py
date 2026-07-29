#Function
# def happy_birthday(name,age):
#     count=1
#     while count <=3:
#      print(f"happy birthday to you: {name}")
#      count +=1

#     print(f"your age is now: {56}")
       
# happy_birthday("Rajesh", 56)

# def second_floor_housekeeping(name):
#    count=1
#    while count<=5:
#     print(f"Responsibility to maintain housekeeping:{name}")
#     count +=1

# second_floor_housekeeping("Mr Imran")

#Scenario:
#You are monitoring a hot boiler. You need to keep checking the temperature, degree by degree, until it cools down to a safe level of 70°C. The boiler starts at 73°C.

# def hot_boiler(temp):                       # Initalization
#     while temp >= 70:                       # Condition: loop runs when the temp is above 70
#         print(f"curent temp: {temp}")       # Action
#         temp -= 1                           # Progress and terminate
        

# hot_boiler(73)
# print("Boiler is safe now")                 

# DATE 24 July 2026
# Problem Statement
#Starting Point: An electric kettle filled with cold water at 20°C.

#Final Goal: Heat the water until it reaches boiling point at 100°C. 
# Each heating cycle increases the temperature by 20°C.


#Human Thinking
#temp=20
#target = 100

#check if temp is less than 100
#if True (Action and Progress) Check and Print temp= temp + 20
#If False stop the heater ,pring water is boiling

#Applying Rule PATTERN 3 ( Iteration using while) with zero assumption words

#Initialization: Set temp=20 and Set target temp=100
#Condition     : while target temp < 100
#Action        : Print heating water
#Progress      : temp=temp +20
#Trmination    : when  target temp =100 loop conditionbecomes false Print water is biling

#Python programming

# #1. Initialization
# temperature=20
# target_temp=100
# print(f"Starting water temp:{temperature}.\n")

# #2. Condition/Decisison  
# while temperature < target_temp:

# #3. Action
#     print(f"Water is hot:{temperature}")

# #4. Progress
#     temperature += 20

# #5. Termination
# print(f"water is boiling: {temperature}")


 #actice Problem #1: The Savings Goal
#he Scenario:
#ou start with $0 in your savings account. Your goal is to reach $100. Every week, you deposit $20.


#Initialization
# saving=0
# target_saving=100

# #Condition/Decisison
# while saving < target_saving:

# #Action
#     print(f"Action: Money deposited & current saving={saving}")

# #Progress
#     saving +=20

# #Termination
# print(f"Goal Achived: Total saving now is {saving}")




          

