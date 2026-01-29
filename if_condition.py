#1. BMI Category Program
# Input from user
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))

# BMI calculation
bmi = weight / (height ** 2)

# BMI category check
if bmi >= 30:
    print("Obesity")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
else:
    print("Underweight")


#2. City to Country Program
# Country-wise city lists
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# User input
city = input("Enter a city name: ")

# Check country
if city in Australia:
    print(city, "is in Australia")
elif city in UAE:
    print(city, "is in UAE")
elif city in India:
    print(city, "is in India")
else:
    print("City not found")


#3. Check if Two Cities Belong to the Same Country
# User input
city1 = input("Enter the first city: ")
city2 = input("Enter the second city: ")

# Check country for first city
if city1 in Australia:
    country1 = "Australia"
elif city1 in UAE:
    country1 = "UAE"
elif city1 in India:
    country1 = "India"
else:
    country1 = None

# Check country for second city
if city2 in Australia:
    country2 = "Australia"
elif city2 in UAE:
    country2 = "UAE"
elif city2 in India:
    country2 = "India"
else:
    country2 = None

# Compare countries
if country1 and country2 and country1 == country2:
    print("Both cities are in", country1)
else:
    print("They don't belong to the same country")


