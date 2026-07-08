# |Step 1 - Do it yourself

### 1. Pseudocode for a function that checks if a string is a palindrome

        1. The function takes string as argument and returns string

        2. create input() for user to input string

        3. Reverse the given string:
         to reverse the string, slice through it starting from the last character

        4. compares reversed string with given string: 
         if string == reversed string, print "string is a palindrome"

        6. Else print "not a palindrome"


### 2. Solution Implementation

```py

def check_palindrome(string) : # definiton of function

    # code is indented to define code blocks
    string = input("Enter string:") # function asks the user for input to be checked
    revword = string[::-1] #input is reversed or sliced through from behind

    if string == revword:  #function compares the given string and the reversed string using if statement
      print("string is a palindrome") # this shows that if statement is true
    else:
      print("not a palindrome") # this shows that if statement is false

check_palindrome('string') # call the function
```

# |Step 2 - Use AI to learn

    Here is the robust version of my code that i came up with after i used AI 

```py
import re

def check_palindrome(string):

    #this block of code deals with edge cases
    string = string.lower()                                #makes function case insensitive
    cleanstring = re.sub(r'[^a-z0-9]', '', string.lower()) #substitutes anything that is not alphanumeric with an empty string
    return cleanstring == cleanstring[::-1]  

user_input = input("Enter string:")                         #user inputs a string for the function to check

if check_palindrome(user_input):
    print("string is a palindrome")                         # if function is true then the user input is a palindrome
else:
    print("not a palindrome")                               # else the user input is not a palindrome
```

    
# |Step 3 - Reflection

    1. by solving the problem myself i learned to understand the question and come up with a step-by-step logic that is unique to me. i learned that AI is only supposed to complement my self developed logic and code not to replace them.

    2. Now i understand that AI is not supposed to replace my critical thinking and problem solving skills

    3. Yes, i can now write similar functions without help
