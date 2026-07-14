# THIS PROJECT IS ABOUT BMI CALCULATOR WE USE IN THIS PROJECT VARIABLE DATATYPE AND INPUT VALUE

# SO LETS START 

print(" -------------persnoal BMI calculator------------ ")

# FIRST STEP :- TAKING A INPUT FROM USERS

weight=float(input(" your weight(in kg):     "))
height=float(input("your height(in cm):      "))

# SECOND STEP :- NOW WE CONVERT HEIGHT METER FROM CENTIMETER 
# WE CAN DIRECT CODE THAT INPUT YOUR HEIGHT IN METER BUT THIS IS FOR CONCEPT CLARITY

height_meter = height/100

# NOW WE CALCULATE BMI ( FORMULA IS WEIGHT/HEIGHT_METERS SQUARE)
# WE USE ** FOR SQUARE IN PYTHON PROGRAMME

BMI= weight/height_meter**2

# WE USE ROUND FUNCTION FOR GOOD RESULT 

print("----=----=----=----=----=----=----=----=----=----=----")

print(f"your BMI IS {round(BMI,  3)}")

print("----=----=----=----=----=----=----=----=----=----=----")