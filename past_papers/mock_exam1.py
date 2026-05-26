import math
from datetime import datetime
import numpy as np
#task A display own email address
if __name__ == "__main__":
    print("juza.watanabe@student.manchesetr.ac.uk")

#task B calculate_sine(t), 2sin(2pift)
def calculate_sine(t):
    f = 11
    ans= 2*math.sin(2*math.pi*f*t)
    return ans
if __name__ =="__main__":
    print(calculate_sine(0.5))

#task C write the text to a file
with open("letters.txt","w") as f:
    f.write("abcde")

#task D using datatime.now() display the current day of the week
today = datetime.now()
day_of_week = today.strftime("%A")
print(day_of_week)

#task E
A = np.array([[1,5,10,6,1],
              [2,4,9,7,1],
              [3,3,8,8,1],
              [4,2,7,9,1],
              [5,1,6,10,1]])
B = np.array([[0,0,0,1,5],
              [1,1,2,1,6],
              [1,1,3,1,7],
              [2,1,4,9,8],
              [2,1,5,0,9]])
x = A @ B

print (x)