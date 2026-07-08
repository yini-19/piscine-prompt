# |1. Modified Palindrome Function

### My first Attempt
```py
import re

user_input = input("Enter string:")

def check_palindrome(string):
    
    user_input = string
    
    # substitute punctuations and spaces with empty string
    user_input= re.sub(r'[^a-z0-9]', '', user_input.lower())
    
    left, right = 0, len(user_input)-1
    while left < right:
        if user_input[left] != user_input[right]: # if the string at index left and right are not equal print their positions and end loop
           return "stops being a palindrome at index", left, "and", right
        else:
            left += 1         # move left point forward by one
            right -= 1        # move right point backwards by one
    return "this is a palindrome"

print(check_palindrome(user_input))     # call function
```

# |2. AI Modified Palindrome Function

```py
import re

def check_palindrome(string):
    
    left, right = 0, len(string)-1
    
    while left < right:
        # move left to next alphanumeric
        while left < right and not string[left].isalnum():
            left += 1

        # move right to previous alphanumeric
        while left< right and not string[right].isalnum():
            right -= 1

        # if the string at index left and right are not equal print their positions and end loop
        if string[left].lower() != string[right].lower():  
           return f"stops being a palindrome at index {left} and {right}"
        else:
            left += 1      # move left point forward by one
            right -= 1     # move right point backwards by one
    return "this is a palindrome"

string = input("Enter string:")
print(check_palindrome(string))
```

# |3. Reflection
    1. My code had space complexity issues because the re.sub creates a new string which means more memory space consumed. This is okay for small strings. But when the strings are large, it slows down the programme.
    Instead of using a clean string, AI adviced me to skip characters during comparison instead. It suggested i use the .isalnum() function to effect the skipping of characters that are not alphanumeric.

    2. AI also helped me to make sure that the position at which the string stopped being a palindrome is the same in the inputed string. Instead of removing spaces and punctuations, I just skipped the characters that weren't alphanumeric using the codes below:

```py
    # Move left to next alphanumeric
    while left < right and not string[left].isalnum():
        left += 1

    # Move right to previous alphanumeric
    while left < right and not string[right].isalnum():
        right -= 1
```

    3. lastly, AI helped me to format the return string properly as follows:
```py
    return f"Stops being a palindrome at index {left} and {right}"
```
    as against my original code which was:
```py
    return "stops being a palindrome at index", left, "and", right
```
    the result of my code gave
    ('stops being a palindrome at index', 2, 'and', 5)
    
    while the formatted one gave
    stops being a palindrome at index 2 and 5