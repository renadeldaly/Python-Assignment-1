# Assignment 1 
## Problem 1: 
ourstring = "Py2th0on3"
ourstring = list(ourstring) 
summ=0
num = []
letters = []
for x in ourstring:
    if x.isalpha():
        letters.append(x)
    else:
        num.append(x)
        summ = summ + int(x)

let = "".join(letters) 
print(summ)
print (let)

## Problem 2:
password = input("Please enter your password: ")
upper = False
special = False
for x in password:
    if x.isupper():
        upper = True
    if password.isalnum() == False :
        special = True  
if 8 <= len(password) <= 16 and upper and special:
    print("Password is Secure")
else:
    print("Password is not Secure")
## Problem 3:
price = int(input("Please enter price: "))
member = input("Please enter yes or no: ")
if price < 50: 
    price_dis = price
elif 100 >= price > 50:  
    price_dis = price - (price * 10 / 100) 
else:
    price_dis = price - (price * 20 / 100)  
if member == "yes":
    price_dis = price_dis - (price_dis * 5 / 100)
else:
    price_dis = price_dis   

print( price_dis)

## Problem 4:
list1 = "Ali,Ben,Sara".split(",") 
list2 = "Ben,Joy,Ali".split(",")  
common_names_list = [name for name in list1 if name in list2]
print(common_names_list)
## Problem 5:
student = {
    "name": "sam",
    "grades" : [95,90,92]  
}
avg = sum(student["grades"]) / 3
print (student ["name"],"average",avg, "- HonorRoll")
## Problem 6:
word1="abc" 
word2= "xyz"
print (''.join (a+b for a,b in zip("abc","xyz")))
## Problem 7:
num = input("enter a multi-digit number: ")
sum1 = int(num[0])+int(num[1])
if sum1 > 9 :
    sum2 = int(str(sum1)[0])+int(str(sum1)[1])
    print (sum2)
else:
    print(sum1)
## Problem 8:
numbers = [1, 1, 2, 3, 3, 3, 4]
result = []
for num in numbers:
    first_elements = [x[0] for x in result]
    if num not in first_elements:
        result.append((num, numbers.count(num)))
print(result)
## Problem 9: 
n = int(input("type a number: "))
f = 1
for i in range(1, n+1):
    f = f * i
s = 0
for j in range(1, n+1):
    s = s + j
if f % s == 0:
    print("Factorial is", f, ", Sum is", s, ".", f, "is divisible by", s)
else:
    print("Factorial is", f, ", Sum is", s, ".", f, "is not divisible by", s)

## Problem 10: 
store = {'apple': 0.5, 'bread': 2.0, 'milk': 1.5}
cart = []

while True:
    action = input("Add, Remove or Done: ")
    if action == "Done":
        break

    item = input("Item: ")

    if action == "Add":
        if item in store:
            cart.append(item)
        else:
            print("Error: Item not found")

    elif action == "Remove":
        if item in cart:
            cart.remove(item)

print("Total Bill: $", sum(store[i] for i in cart))
## Problem 11:
sentence = input("please write a word: ")
cleaned = ""
for char in sentence:
    if char != " ":
        cleaned = cleaned + char.lower()
palindrome = (cleaned == cleaned[::-1])
print(palindrome)
## Problem 12:
n = int(input("type a number of n = : "))
i = 1
while i <= n:
    j = 1
    line = ""
    while j <= n:
        line = line + str(i) + " "
        j = j + 1
    print(line)
    i = i + 1

## Problem 13:
nums = [1, 5, 2, 6, 3]
peaks = []
for i in range(1, len(nums)-1):
    if nums[i] > nums[i-1] and nums[i] > nums[i+1]:
        peaks = peaks + [nums[i]]
print("Peaks:", peaks)
## Problem 14:
d = {'A':1,'B':2,'C':1}
f = {}
for x in d:
    y = d[x]
    if y in f:
        f[y] = f[y] + [x]
    else:
        f[y] = [x]
print(f)
## Problem 15: 
s = input("type a word: ")
vowels = 'aeiou'
d = {}
i = 0
while i < len(s):
    c = s[i].lower()
    if c in vowels:
        if c in d:
            d[c] = d[c] + [i]
        else:
            d[c] = [i]
    i = i + 1
print(d)
