from datetime import datetime 
user_name = input("Enter your name: ")
while True:
    try :
        user_input =input("Enter your birth date Format (Y-M-D)! Example(2000-5-13):? ")
        birth_input = datetime.strptime(user_input, "%Y-%m-%d").date()
        current_date = datetime.now().date()
        if birth_input > current_date:
            print("Are you have been born in the future? Try again.")
            continue
        break
        
    except ValueError:
        print("Enter valid date , Try again please")

user_age = current_date.year - birth_input.year - ((current_date.month , current_date.day) < (birth_input.month ,birth_input.day ))
print(f"Hello {user_name} , You are {user_age} years old !")
if user_age >= 18 :
    print("You got a career to build !")
else :
    print("You still young take your time")