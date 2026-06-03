name = "Jennifer"
name = name.title()
age = 11
dob = "07-10-2013"
# if age>18:
#     print("Adult")
# else:    print("Minor")

# f-string

print(f"My name is {name}")

list = [99, 85, 1, 4, 5, 7, 13, 50]

# Modify the list using append

list.append(55)
print(list)

list.insert(2, 25)
print(list)

list.remove(5)
print(list)

list.pop()
print(list)

list.sort()
print(f"sort method: {list}")
list.reverse()
print(f"reverse method: {list}")

girl = {"name": "Jennifer", "age": 11, "score": 90}

# access item in dictionary

print(girl["name"])
print(girl.get("Model"))

# add an update value in dictionary

girl["grade"] = "A"
girl["score"] = 92

print(f"This is my profile: {girl}")

del girl["age"]
print(f"This is my profile: {girl}")