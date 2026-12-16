#Q9: take 2 variables a & b
a = 24
b = 28
print("The value of a:", a)
print("The value of b:", b)

#Q10: create a list with 5 operations
list = ["one", "two", "three", 4, 5, 6, 7, 8, 9, 10]
print("\nThis is normal list:",list)

list.pop()
print("This is the list with pop opernation:",list)

list.append(11)
print("This is the list with append operation:",list)

list.remove(6)
print("This is the list with remove operation:", list)

list.insert(5, 99)
print("This is the list with insert operation:",list)

short_list = list[3:]
print("This is the list wiht range operation:",short_list)

#Q11: create a dictionary
dict = {
    "Name":"Abdur Rahaman Islam",
    "Age":20,
    "City": "Mumbai",
    "Pincode":400065,
    "Class": "TYCS"
}
print("\nThis is my dictionary with key-value pair:",dict)

#Q12: create a variable with string value and cound length
var = "\nThis is the string of the variable var"
print(var)
print("The length of the variable is:", len(var))

#Q13: create a variable and print last 5 elements
var2 = 10, 20, 30, 40, 50, 60, 70, 80, 90, 100
print("\nThe 5 last elements are:", var2[5:])

#Q14: create a tuple and count the length of the tuple
tup = (11, 22, 33, 44, 55)
print("\nThe length of the tuple is:", len(tup))

#Q15: create a list and update the 5th element
list2 = [101, 202, 303, 404, 505, 606, 707, 808, 909, 1010]
print("\nThis is the actual list:", list2)

list2[4] = 44
print("This is the updated list:", list2)
