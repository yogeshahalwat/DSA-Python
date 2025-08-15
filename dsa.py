__author__ = "Yogesh Kumar"
__date__ = "30/7/2025"
__task__ = "DSA"


# ================================

# functions

# data = [
#     {"names": "apple", "prices": 0.5, "qt": 20},
#     {"name": "orange", "price": 0.9, "qty": 20},
#     {"name": "mango", "price": 20, "qty": 3}
# ]
# calculate total cost
# def calculate_cost(data):
#     cost = {}
#     cost["total_price"]=0
#     for i in data:
#         cost[i.get("name")] = i.get("price") * i.get("qty")
#         cost["total_price"] += i.get("price") * i.get("qty")
#     return cost
#
# print(calculate_cost(data))

# alternative approach  # use values() to get all values of dict and then sum and dict comprehension
# def calculate_cost(data):
#     cost = {item.get("name", "item"): item.get("price", 0) * item.get("qty", 0) for item in data}
#     cost["total_cost"] = sum(cost.values())
#     return cost
#
# print(calculate_cost(data))

# check if string is a palindrome # aba

# def is_palindrome(data):
#     new= list(data)[::-1]
#     temp=''.join(new)
#     if data == temp:
#         return 'palindrome'
#     else:
#         return 'not palindrome'
# print(is_palindrome("nvn"))

# alrenative approach
# def is_palindrome(string):
#     temp =string[::-1]
#     if string == temp:
#         return 'palindrome'
#     else:
#         return 'not palindrome'
# print(is_palindrome("aba"))

# alternative approch
# def is_palindrome(string):
#     temp = ''
#     for char in string:
#         temp = char + temp
#     if temp == string:
#         print(temp)
#         return 'palindrome'
#     else:
#         return 'not palindrome'
#
# print(is_palindrome("aa aa aa"))

#alternative approch # reversed(0 return a itterator work on string, list, or any sequance
# def is_palindrom(string):
#     rev = reversed(string)
#     if string == ''.join(rev):
#         return 'palindrome'
#     else:
#         return 'not palindrome'
# print(is_palindrom('nvn'))

# def is_palindrome(string):
#     if string == string[::-1]:
#         return 'palindrome'
#     else:
#         return 'not palindrome'
# print(is_palindrome("aba"))

# factorial using recursion

# def factorial(num):
#     if num ==0 or num == 1:
#         return 1
#     else:
#         return num * factorial(num-1)
#
# """In Short
#
# The function “goes down” (recursively) until it hits 1.
# Then, it “comes back up” (returns values) and multiplies all the numbers together.
# This process solves the factorial problem."""
#
#
# print(factorial(5))

# count the char from the string
# test = "my name is yogesh"
# result = {}
# for i in test:
#     if i in result:
#         result[i]+=1
#     else:
#         result[i]=1
# print(result)







































