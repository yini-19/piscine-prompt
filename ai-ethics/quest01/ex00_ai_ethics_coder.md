# |Part A: The Critical Distinction

## 1. My honest answers

    * I use AI after attempting to solve problems  myself. I use AI to point out what i have missed and other better solutions.

    * I only ask AI for solutions after I have tried solving the problem myself.

    * I can explain code that i have written myself and submitted myself without the help of AI

    * If AI was suddenly unavailable during an exam or unterview, I would reason out the logic for the exam questions myself because i am now learning to tackle problems myself before relying on AI.

## 2. My current pattern

    * Learner B: I first attempt the problem before I use AI to explore deeper.
    * I try to understand why my code works before i use AI to check if there are other appraoches to it 

## 3. Where I am now

    I am learning to deduce logic on my own and solve problems myself.I want to be capable of understanding every code i write and knowing every edge case possible. I want to know every other possible way there is to solving any particular problem i am solving. 

# |Part B: The Wrong Way vs. The Right Way

### Pseudocode for for a palindrome check

    * Import regular expressions module.

    * Define a check_palindrome function.

    * Initialize a global variable called user_input. it will recieve input from users.

    * Initialize left and right variables as the index of the first character and the index of the last character respectively.
        index of the last character = lenght of string minus one

    * while left is less than right:

        while the left index < the right index and the character at the left index is not alphanumeric:
            increment left by one

        while the left index < the right index and the character at the right index is not alphanumeric:
            decrement right by one

        if the string at the left index != the string at right index(convert both to lower case using .lower()):
            print "String is not a palindrome"
        else:
            left += 1
            right -= 1
        return "string is a palindrome"

    * print(check_palindrome(user_input))

### Implementation of Solution

```py
import re

user_input = input("Enter String:")     # global variable that recieves input from user

def check_palindrome(string):

    left, right = 0, len(string)-1   

    while left < right:

        # move left point forward by one
        while left < right and not string[left].isalnum():
            left += 1

        # move right point backward by one
        while left < right and not string[right].isalnum():
            right -= 1

        # convert to lowercase and compare string at right and string at left
        if string[left].lower() != string[right].lower():
            return "string is not a palindrome"   
        else:                       
            left += 1
            right -= 1
    return "string is a palindrome"

print(check_palindrome(user_input))  
```
### Strategic AI Use

```py
mport re

user_input = input("Enter String:")

def check_palindrome(string):
    left, right = 0, len(string) - 1

    while left < right:

        # Move left pointer forward by one
        while left < right and not string[left].isalnum():
            left += 1

        # Move right pointer backwards by one
        while left < right and not string[right].isalnum():
            right -= 1

        # convert to lowercase and compare string at right and string at left
        if string[left].casefold() != string[right].casefold():
            return "string is not a palindrome"

        left += 1
        right -= 1
  
    return "string is a palindrome"

print(check_palindrome(user_input))
```
    1. Time complexity is O(n). The lenght of the string determines the runtime because each character is visited at most once by eihter the left or the right pointer 

    2. i used the .lower() function which can not convert all characters. with the help of AI, I was able to use .casefold() which is unicode aware and can change case of unicode characters.

    3. for long string, the runtime will be longer as runtime depends on the lenght of the string. 

### Reflection

    * I my struggle to solve the problems before me, I learned that it is the best way to learn because, you learn what doesn't work before you know what works. What you learn by struggling doesn't easily leave you

    * Using AI to just get answers would have left me clueless about the problem

    * I can now code similar functions like reversing a string or finding duplicates without using AI

    * The Mental model that i have builded is to first attempt solving a problem in my own way then later use AI to explore deeper solutions and cases that i have not considered that could constitute loopholes in my code.


# |Part C: Testing Your Understanding

```py
def check_palindrome(string):
    left, right = 0, len(string)-1

    while left < right:

        while left < right and not string[left].isalnum():
            left += 1
        
        while left < right and not string[right].isalnum():
            right -= 1
        
        if string[left].casefold() != string[right].casefold():
            return f"stops being a palindrone at index {left} and {right}"

        left += 1
        right -= 1

    return "string is a palindrome"

    user_input = input("Enter String:")

    print(check_palindrome(user_input))
```

# |Part D: The Fairness Contract

1. I will use AI when:

    * After I've attempted a problem for at least 20 minutes

    * To understand why my solution works/doesn't

    * To explore alternatives after I have a working solution

    * [add your rules]

2. I will NOT use AI when:

    * I haven't tried the problem myself

    * I'm taking an assessment or test

    * I need to build fundamentals

    * [add your rules]

3. I know I'm using AI fairly when:

    * I can explain my code without looking at AI's response

    * I could solve similar problems without AI

    * I feel more confident in my abilities

    * [add your rules]


Yiyakazah Nicodemus,  19th, Feb, 2026

# |Part E: Real-World Scenario Analysis

#### Interview:

    If I always rely on AI, the question "Explain how you'd implement a caching system" will prove very difficult because i have trained my mind to outsource the thinking process to AI. So thinking  to bring out a solution will be difficult

#### Production bug:

    When AI is unavailable, one has to understand the concept of the project and understand the code too in order to debug the code efficiently.

#### New tech with little documentation:
    
    Handling new tech that has little or no documentation will surely be more difficult than it should if I am not accostomed to reading docs and experimenting in order to learn. reading docs and any other resource I can find on the tech will help me in experimenting with the tech which in turn will help me become good at that tech.

#### How fair use of AI prepares me for the above scenarios

    Using AI fairly means that one attempts problems themselves before giving their solution to AI to modify. Using AI fairly will help me to be useful and productive when AI is unavailable. I will be able to bring solutions without AI.

# |Part F: Building Irreplaceable Skills

| Skill     | Description        | Rating | Improvement Plan          |
|----|----|----|----|
|Problem Decomposition |Breaking down problems logically | 3/5 |Take on more projects to practicalise breaking down projects logically |    
|Systems Thinking |Understanding how components interact | 2/5 |Take on more Projects in order to understand practically how components work |  
|Critical Evaluation |Knowing when code is wrong or inefficient | 3/5 |Doing more projects and research more edge cases of any project i am working on |    
|Debugging Mindset |Investigating unexpected behaviour | 3/5 |research on bugs and how tackle them. Use AI to complement code and point out loop holes |    
|Conceptual Understanding |Knowing WHY, not just HOW | 3/5 |always have a good understanding of project before starting. understand the problem it is solving. Come up with proper logic to solve the problem |


### Systems Thinking is my lowest-rated skill

### Improvement Plan
    
    1. first of all, I will read documentation and use online coding resources like w3schools to learn basics and components of language used and how they relate to each other.
    
    2. I will Implement knowledge by carrying out small projects
    
    3. get my projects audited by peers who have an understanding of the system



