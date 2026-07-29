#Functions arre just tasks. There are inbuils function in python . eg print(). len(),
#rangs()  each one does it own task
#function is just a name followed by parenthesis

print("Hello World")
#whatever goes inside the parenthesisis is what the function works on

#what if we want to make our own
# def my_function():
#     #everything indented after this belongs to this function
#     print("Hello")
#     print("Hi")

    #to use it we have to call it, calling the function is easy write its name folowed by parentheisis

# my_function()

#there are four types of functions 
# def my_function(): # do this , then do this & finally do this.
# def my_function(something) do this with something, then do this , finally do this
# def my_ function( ):do this, then do this, finally get result,return result
#def my_function(): do this with something  , then do this , finally get result,return result, when we call we store the result in the variable.

#pay close atention to the keyword the return

# def square(number):
#    return number * number
# result = square(4)
# print(result)

# # a function can also return more than one value

# def calculate_stats(a,b):
#    return a+b, a-b
# sum_result, diff_result= calculate_stats(10,5)
# print(sum_result,diff_result)

#default argument sometimes the function already knows the value
# def greet(name = "Guest"):
#     print("Hello",name)

# greet()
# greet("Amit")

# def user_information(name,age):
#     print(name,age)

# user_information("Amit",25)
# user_information(age=25,name="Amit")

#sometimes we dont know in advance know how amny values a functin will receive  thats when keywords args and kwargs 
# def add_numbers(*numbers):
#     return sum(numbers)

# sum_result=add_numbers(1, 2, 3, 4)
# print(sum_result)

# def user_details(**information):
#     print(information)

# user_details(name='Amit', age=25)

#scope-local vs global  scope decide where variable lives, variable inside a function only live inside it
# x = 10              #x is created outside a function this is a global variable
# def show():
#     x = 5           #this one is local to the function
#     print(x)

# show()
# print(x)

#another way to write a function and is given by lambda called lambda function
#there is no return
#use lambda when the logic is short, less and less complex


