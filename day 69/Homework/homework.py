# 1
# https://www.codewars.com/kata/57a0556c7cb1f31ab3000ad7/train/python

def make_upper_case(s):
    return s.upper()



# 2
# https://www.codewars.com/kata/59342039eb450e39970000a6/train/python

def odd_count(n):
    return n//2


# 3
# https://www.codewars.com/kata/59dd3ccdded72fc78b000b25/train/python

def whatday(num):
    if num == 1:
        return "Sunday"
    elif num == 2:
        return "Monday"
    elif num == 3:
        return "Tuesday"
    elif num == 4:
        return "Wednesday"
    elif num == 5:
        return "Thursday"
    elif num == 6:
        return "Friday"
    elif num == 7:
        return "Saturday"
    else:
        return "Wrong, please enter a number between 1 and 7"



# 4
# https://www.codewars.com/kata/50ee6b0bdeab583673000025/train/python

a = "code"
b = "wa.rs"
name = a + b


# 5
# https://www.codewars.com/kata/56170e844da7c6f647000063/train/python

def people_with_age_drink(age):
    if age < 14:
        return "drink toddy"
    elif age < 18:
        return "drink coke"
    elif age < 21:
        return "drink beer"
    else:
        return "drink whisky"