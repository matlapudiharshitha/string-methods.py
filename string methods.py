#startswith()
name = "Harshitha"
print(name.startswith("H"))
print(name.startswith("r"))
print(name.startswith("har"))
print(name.startswith("sha"))
print(name.startswith("Har"))


name = "9346661343"
print(name.startswith("934"))
print(name.startswith("666"))
#endswith()
name = "pravallika"
print(name.endswith("a"))
print(name.endswith("ka"))
#index() or find()
name = "Harshitha"
print(name.index("i"))
print(name.index("t"))
print(name.find("e"))
print(name.find("o"))

#swapcase() swapping upper case letter into lower case lowercase into upper case letter called swapcase()
name = "haRSHithA"
print(name.swapcase())
#strip() removes the spaces from the beginning and end of the string 
name = "  prava llika "
print(name.strip())
print(name.strip())

#lstrip() removes the space from the left side of the string 
name = "  harshitha"
print(name.lstrip())
#rstrip() removes the space from the right side of the string 
name = "harshitha  "
print(name.rstrip())

#split() splits the string into a list of words based on the separator provided 
fruits = "apple,banana,cherry"
print(fruits.split( ","))

#zfill() adds zeros to the left of the string until it reaches the specified width 
number = "42"
print(number.zfill(4))
print(number.zfill(10))

#concatenation two or more strings
name = "Harshitha"
city = "Hyderabad"
print(name + " lives in " + city)
first_name ="harshi"
last_name = "tha"
full_name = first_name + last_name
print(full_name)

#space with concatenation 
first_name = "harshi"
last_name = "tha"
full_name = first_name + " " + last_name
print(full_name)

#formate in string valuse ni placeholder use chesi insert cheythaniki format() method use chestham
name = "Harshitha"
age = 22
print("My name is {} and I am {} years old.".format(name, age))
sentence = "My name is {0} and I am {1} years old."
print(sentence.format(name, age))

name ="Harshitha"
age = 22 
course ="data science"
city="Machilipatnam"
print("my name is {} and i am {} years old. iam learning {} in {}.".format(name, age, course, city))