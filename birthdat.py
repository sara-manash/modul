from datetime import datetime
today=datetime.now()
while True:
    birthdate=input("Enter your birthdate (YYYY-MM-DD): ")
    try:
        birthdate=datetime.strptime(birthdate,"%Y-%m-%d")
        break
    except ValueError:
        print("yanlis format")

age=today.year-birthdate.year
if today.month<birthdate.monthor (today.month==birthdate.month and today.day<birthdate.day):
    age-=1
print("Your age is:",age)
