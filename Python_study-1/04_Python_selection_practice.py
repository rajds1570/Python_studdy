#1."In Iteration (Loops): We check the Variable against a Limit In a while loop, 
# the variable is changing over time (progressing step-by-step). So our focus is on watching the variable to see 
# if it reached a ceiling or target.Your focus: "Is the variable still under the limit?
# "Example: while battery < 100:Why: The variable battery changes (10, 40, 70, 100), so we keep testing 
# the growing variable.2. In Selection (Decisions): We check the Variable for a Specific ValueIn an if statement, 
# we take a snapshot in time. The variable stays fixed at one value, 
# and we are asking: "Which specific value does this variable hold right now?
# "Your focus: "Is the value inside the variable equal to RED, YELLOW, or GREEN?
# "Example: if light_color == "RED":Why: The variable light_color isn't growing or counting; it's holding a specific state, 
# so we compare it directly against specific values.The Side-by-Side ComparisonFeatureIteration (while)Selection 
# (if / elif / else)Variable's RoleDynamic (changes with each loop step)Static (holds one value for the check)Condition 
# StyleRange / Limit comparison (<, >, <=)Direct value equality (==, !=) or threshold checkQuestion Asked
# "Has the variable reached the goal yet?""Which value does the variable match right now?"Key Rule of Thumb:
# Use Iteration when you need to count up or down until a condition is met.Use Selection when you need to choose a path 
# # based on what value you are given."


# The 5-Step Selection Framework
# Problem Definition / State: Set up the starting data (e.g., input values).

# Condition / Decision: Check options using if, elif, else.

# Action: Perform the specific action for the matching condition.

# Evaluation: Determine which branch evaluated to True.

# Completion / Termination: Complete the decision and display the final outcome.


# Everyday Topic #1: Traffic Light Signal
# Human Logic
# Problem statement: light_colour == Red
#Condition / Decesion : Check if light is Red, Yellow or Other
#Action :    If Red -Stop
        #    If Yellow-slow
        #    Other-Go
#Evaluation: Light is Red so match foud at condition 1 only
#Completion/Termination: Stop at intersection only

#Computer logic
# Initilization    : light_colour = Red
#Condition/Decesion: Is colour == Red ?
                    # Is colour == Yellow?
#                     other     == ?

#Action:              is clour== Red
#     True                                             False
#   Print Stop                                     Is colour ==yellow 
#                                       True                            False
#                                       print slow                     print go  
# Completion: Decision complete. Exit      
