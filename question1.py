import math

def calculate_volume():
    r = 2.5
    return (4/3)*math.pi*r**3

if __name__ == "__main__":
    print(f"{calculate_volume():.4f}")


#create python dictionary
components= {"R":1000, "L":0.01, "C":1e-6}
print(components["C"])


#for loop, calculate sum of square value from 1 to 10
total = 0
for i in range (1,11):
    total +=i**2
print(total)


user_input = input("enter value")
try:
    ui=float(user_input)
    print(f"{ui**2:.3f}")
except ValueError:
    print("Error")