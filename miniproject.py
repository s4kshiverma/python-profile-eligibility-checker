name = input("what is yoour name?")
age = int(input("How old are you?a"))
city = input("where do u live")
color = input("what is your favorite color?")
has_id = input("Do u have a id?(yes/no)")
print("======YOUR PROFILE======")
print("Name:",name)
print("Age:",age)
print("City:",city)
print("Favorite color:",color)
print("lets determine age category")
if age>=18:
    print("Adult")
else:
    print("Teenager")
print("lets check eligiblity")
if age>=18 and has_id=="yes":
    status = "eligible"
    print("You are eligible")
else :
    status = "Not eligible"
    print("You are not eligible")
print("hii",name,"You are",age,"years old.")
print("You live in",city,"and your favorite color is",color)
if status== "eligible":
    print("You are eligible to enter.Have fun")

