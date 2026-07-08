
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