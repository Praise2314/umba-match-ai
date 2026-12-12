print("Hello, Umba")

product = "Retinol Serum"
strength = "0.5%"
shelf = ["Retinol", "Niacinamide", "Vitamin C"]
shelf.append("Glycolic Acid") # .append means add to shlef list to start at in []
#print(shelf[3])
product = {"name": "Retinol Serum",
           "strength": 0.2  } # This is a dictionary, which is a key-value pair. The key is "name" and the value is "Retinol Serum". The key is "strength" and the value is 0.5.

#print(product["name"], product["strength"])
#for item in shelf: #for means: for each one
#    print("Checking", item)
#if product["strength"] > 0.3: #if means: if the condition is true, then do the following
#    print("Strong Retinol Start Slowly")

# my_shelf

my_shelf = [
  {"name": "Retinol Serum", "strength": 0.5},
  {"name": "Vitamin C Serum", "strength": 0.1}
]
#Functions are a way to group code together and give it a name. This allows you to reuse the code without having to write it again. Functions can take inputs, called parameters, and can return outputs.
def check(item):
    if item["strength"] > 0.3:
        print("Careful with, " + item["name"])
for product in my_shelf:
    check(product)

#Functions can also be used to create new data. For example, we can create a function that takes a name and strength and returns a new product dictionary.
def is_strong(item):
    return item["strength"] > 0.3
for product in my_shelf:
    if is_strong(product):
        print(product["name"], "is strong")
    else:
        print(product["name"], "is gentle")

# Assignment 1
#cart = {"name": "Cleanser", "name": "Toner", "name": "Sunscreen"}# Wrong code

# correct code
cart = [ "Cleanser", "Toner", "Sunscreen"] # This is a list, which is a collection of items. The items are separated by commas and enclosed in square brackets. The items can be of any data type.
print(cart[1]) # This will print the second item in the list, which is "Toner". The index starts at 0, so the first item is at index 0, the second item is at index 1, and so on.

# Assignment 2
serum = {"name": "Niacinamide Serum", "strength": 0.1}
print(serum["name"])

#Assignment 3
routine = ["Cleaser", "Moisturiser", "Sunscreen"]
for step in routine:
    print("Apply", step)

#Assignment 4
price = 4500
if price > 5000:
    print("Expensive")
else:
    print("Affordable")

#Assignment 5
#def greet(name):
    
#    print("Welcome to Umba", name)
#name = input("What is your name?")
#greet(name)

#Assignment 6
shelf = ["Retinol", "Vitamin C"]
shelf.append("Sunscreen")

if "Sunscreen" in shelf:
    print("Protected")

#Assignment 7
def is_cheap(price):
    return price < 3000
is_cheap(2500) #     This will return True because 2500 is less than 3000
print(is_cheap(2500)) # This will print True because 2500 is less than 3000

#Assignment 8 & 9
product = [{"name": "Retinol", "strength": 0.5},
           {"name": "Toner", "strength": 0.1}]
for p in product:
    if p["strength"] > 0.3:
        print( "Careful with", p["name"] )
    else:
        print("Safe", p["name"] )

#Assignment 10
def is_strong(item):
    return item["strength"] > 0.3
for product in product:
    if is_strong(product):
        print(product["name"], "needs a night routine")
