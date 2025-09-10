# SOLUTIONS TO THE ASSIGNMENT QUESTIONS

import math
print("PROBLEM 1: VARIABLES AND DATA TYPES")
city_name = "Lagos"
population = 15000000
coordinates = (6.5244, 3.3792)
is_capital = False
assumed_area = 1000
population_density = population/assumed_area
print("City: ", city_name, type(city_name))
print("Population: ", population, type(population))
print("Coordinates: ", coordinates, type(coordinates))
print("Is_capital: ", is_capital, type(is_capital))
print("Population Density: ", population_density, "people per km**2")

print("\nPROBLEM 2:LISTS AND BASIC OPERATIONS")
cities = ["Lagos", "Abuja", "Kano", "Ibadan", "Port Harcourt"]
print(cities)
cities.append("Benin City")
print(cities)
cities.insert(2, "Kaduna")
print(cities)
print("Length of the list: ", len(cities))
print(sorted(cities))
print(cities[1::2])

print("\nPROBLEM 3:DICTIONARIES")
city_data = {
    "Lagos": {"population": 15000000, "region": "Southwest"},
    "Abuja": {"population": 3000000, "region": "North Central"},
    "kano": {"population": 4000000, "region": "Northwest"}
}
city_data.update({"Enugun": {"population": 722000, "region": "Southeast"}})
print(city_data)
city_data["Lagos"]["population"] = 16000000
print(city_data)
print(city_data.keys())
print("Abuja Region: ", city_data["Abuja"]["region"])
total_population = sum(p["population"] for p in city_data.values())
print("Total Population of all Cities: ", total_population)

print("\nPROBLEM 4:LOOPS")
print("    PART A :")
# for loop of numbers 1 to 10
for number in range(1, 11):
    print(number)
# for loop to interate the string "PYTHON"
for x in "PYTHON":
    print(x)
# for loop to calculate the sum of numbers 1 to 100
sum_total = 0
for n in range(1, 101):
    sum_total += 1
print(sum_total)
print("   PART B :")
# while loop to print vumbers from 10 to 1
n = 10
while n > 0:
    print(n)
    n -= 1
n = 1001
while True:
    if n % 17 == 0:
        print(n)
        break
    n += 1

print("\nPROBLEM 5:CONDITIONAL STATEMENTS")


def classify_temperature(temp):
    if temp > 30:
        return "Hot"
    elif temp > 20 and temp < 30:
        return "Warm"
    elif temp > 10 and temp < 19:
        return "Cool"
    else:
        return "cold"


print("Temperature 35 degree celcius: ", classify_temperature(35))
print("Temperature 25 degree celcius: ", classify_temperature(25))
print("Temperature 15 degree celcius: ", classify_temperature(15))
print("Temperature 5 degree celcius: ", classify_temperature(5))

print("\nPROOBLEM 6:FUNCTIONS")
print("   PART A :")
# Basic Function


def calculate_distance(x1, x2, y1, y2):
    distance = math.sqrt(((x2-x1))**2) + ((y2-y1)**2)
    print(distance)


calculate_distance(0, 3, 0, 4)
print("   PART B :")
# Function with Default Parameters


def greet_user(name, greeting="Hello"):
    print(greeting, name)


greet_user("Tolu!")
greet_user("Paschal", "Hi")
print("   PART C :")
# Functions Returning Multiple Values


def analyse_numbers(numbers):
    print(max(numbers))
    print(min(numbers))
    print(sum(numbers) / len(numbers))


numbers = [10, 25, 30, 15, 40,]
analyse_numbers(numbers)

print("\nPROBLEM 7:STRING OPERATIONS")
location = "Lagos, Nigeria, West Africa"
print(location.upper())
print(location.split(","))
print(location.replace("West Africa", "Western Africa"))
# To check if the string contains "Nigeria"
contains_nigeria = "Nigeria" in location
print("Contains \"Nigeria\": ", contains_nigeria)
# TO count how many times "a" appears (case sensitive)
count_a = location.lower().count("a")
print("Count of \"a\": ", count_a)
print("\n PROBLEM 8")
# write a program that create a file called cities.text
print('\ncreate file name "cities.txt"')
file = os.path.expanduser("~/Downloads/file.txt")
with open(file,"w") as f:
    f.write("lagos,15000000\n")
    f.write("Abuja,3000000\n")
    f.write("Kano,4000000\n")

    ##read the file and print each line
print('read the file and print each line\n')
try:
    with open(file , "r") as f:
        for i in f:
            print(i)
        for i in f:
            city,population = i.strip().split(",")
            population_total +=int(population)
            print(population_total)
except ValueError:
    print("invlid value")
except FileExistsError:
    print("file already exist ")
except FileNotFoundError:
    print("Error file not found")

## problem 9
print("PROBLEM 9")

print('')
# given
numbers = [1,2,3,4,5,6,7,8,9,10]

# create a list of all squared number
print("\n squared numbers \n")
print([i**2 for i in numbers])
#even numbers only
print("a list of even numbers only")
print("")
even=[i for i in numbers if i%2==0]
print(even)
# a list of numbers greater than 5
print("a list of number greater than 5")
greater=[i for i in numbers if i>5]
print(greater)
print("\n PROBLEM 10")
# Ask user to input 2 numbers
print("calculator")
first_num = int(input("Enter first number :"))
second_num = int(input("Enter second number :"))
try :
    print(f"{first_num}/{second_num} =",first_num/second_num)

except ZeroDivisionError:
    print("Error can not divid by zero")
except ValueError:
    print('input must be a number')
finally:
    print("calculation completed"
