#control flow is python deciding what to run and what to skip and this decision always starts with one word if
#if means statement is something is true
# if True:
#     print("Hello")

# age = 20

# if age >=18:
#     print("You can vote")


# age = 15

# if age >=18:
#     print("You can vote")  # if the condition is fault use else
   
# else:
#     print("You cannot vote yet")

# sometime it is not always yes or no sometime it may be maybe , elif comes into play

# marks = 72

# if marks >= 90:
#     print("Grade A")
# elif marks >=60:
#     print("Grade B")
# else:
#     print("Grade C")

#you can put an if in if , this is called nested if

# age = 22           # decalre the variables
# has_id = False

# if age <=26:
#     if has_id:
#      print("Entry Allowed")
#     else:
#      print("ID required")

# else:
#      print("To Young")
     
#sometmes you write the structure but not the logic , then pass comes into picture

# age = 16

# if age >=18:
#  pass 
# else:
#  print("Not allowed")

 #there is also a short hand if

 #condition can be combine using and, and or
logged_in= True
has_subscription= True

# if logged_in and has_subscription :
#   print("Access premium content")
# else:
#   print("please log in")

#Repitition (Loops)
# count = 1             # while loop use when condition decide
# while count <=5:
#     print(count)
#     count +=1

# count=1                 #for loop go through one item at a time use when range or itenm deicde 
# for count in range (1,5):
#      print(count)

#you can control the loo from indeide the loop
#Beak stoop the loop completely
for i in range(1,10):
    if i == 5:
     break
print(i)

#Continue
for i in range(1,10):
   if i == 3:
    continue
   print(i)