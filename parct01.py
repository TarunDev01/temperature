# program that accepts the temperature 
temp= int(input("Enter temperature i celcius: "))

if temp < 15:
    print("The weather is COLD: ")
elif 15 <= temp <= 30:
    print("The weather is NORMAL: ")
else:
    print("The weather is HOT: ")
            