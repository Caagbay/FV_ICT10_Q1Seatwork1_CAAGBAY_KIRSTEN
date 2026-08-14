# Seatwork 1
from pyscript import display, document


fullname = 'Kirsten Reyes Caagbay'  # string
age2026 = 15  # integer
height165 = 165.0 #float
is_new_student = False #boolean
favorite_countries = ["Japan", "Singapore", "Switzerland"]  #list
my_profile = {"color": "Fawn Yellow",
"car_brand": "Toyota", "shoe_size": 8, "best_friend": "irene"}  #dict
favorite_fruits = {"Mango", "Apple", "Banana", "Strawberries", "Melon"}  # set
days_of_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")  #tuple

display(f'Hello! My name is {fullname}. I am {age2026} years old, {height165} cm tall, and new student is {is_new_student}. My favorite countries are {favorite_countries}, my profile is {my_profile}, my fruits are {favorite_fruits}, and days of the week are {days_of_week}.',target='result',)
