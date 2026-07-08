## |Provided code

```py
def add_number(a, b):
    
    return a + b

a = input("Enter first num:")
b = input("Enter second num:")

print(add_number(a, b))
```
## Prompting AI as a Mentor

"Act as a mentor reviewing this code. Provide corrections and explain improvements."

**Output**

Good start! Your function works syntactically, but there’s an important issue: **`input()` returns text (strings), not numbers.** So your program will **join the inputs instead of adding them numerically.**

For example, if the user enters:

```
2
3
```

Your program prints:

```
23
```

instead of:

```
5
```

---

## Corrected Code

```python
def add_number(a, b):
    return a + b

a = float(input("Enter first num: "))
b = float(input("Enter second num: "))

print(add_number(a, b))
```

---

## What Was Wrong

### 1. Inputs Were Strings

```python
a = input("Enter first num:")
b = input("Enter second num:")
```

`input()` always returns a string, so `"2" + "3"` becomes `"23"` instead of `5`.

**Fix:** Convert to numbers using `int()` or `float()`:

```python
a = float(input("Enter first num: "))
b = float(input("Enter second num: "))
```

Use:

* `int()` → whole numbers (e.g., 2, 10)
* `float()` → decimals (e.g., 2.5, 3.14)

---

## Suggested Improvements

### 1. Better Function Name

Your function name is okay, but plural is clearer:

```python
def add_numbers(a, b):
```

---

### 2. Add Error Handling (More Advanced)

Prevents crashes if the user types text instead of a number:

```python
def add_numbers(a, b):
    return a + b

try:
    a = float(input("Enter first num: "))
    b = float(input("Enter second num: "))
    print(add_numbers(a, b))
except ValueError:
    print("Please enter valid numbers.")
```

---

## Mentor Tips

You did well with:

* Creating a function ✔️
* Using parameters ✔️
* Returning a value ✔️
* Calling the function ✔️

That’s exactly how functions should be used.

---

4. ## Review

    The role of the mentor is expected to be constructive and supportive in correction and thats what the this feedback shows. The role influenced the feed back style.


