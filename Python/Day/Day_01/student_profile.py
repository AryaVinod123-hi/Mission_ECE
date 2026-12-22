name = input("What is your name? ")
age = int(input("How old are you? "))
dream = input("What is your dream career? ")

print("\n----- YOUR PROFILE -----")
print("Name:", name)
print("Age:", age)
print("Dream:", dream)

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

print("Welcome to your Python journey!")