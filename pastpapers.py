#taska email
if __name__ == "__main__" :
    print("juza.watanabe@student.manchester.ac.uk")

#taskb calculate_sine(t) returning 2*sin(2pift) at 11Hz
import math
def calculate_sine(t):
    f = 11
    return 2*math.sin(2*math.pi*f*t)

if __name__ == "__main__":
    print(calculate_sine(0.05))

#taskb magnitude of complex number a+jb with a=7, b from input
import cmath
if __name__ == "__main__":
 b = float(input("enter value b"))
 z = complex(7,b)
 print(f"{abs(z):.3f}")

#taskc write abcdef to letter.txt
if __name__ == "__main__":
   with open("letters.txt","w") as f:
      f.write ("abcde")

#taskc read leeters.txt and print Hello text on one line
if __name__ == "__main__":
   with open("letters.txt","r")as f:
      text = f.read().split()
print(f"Hello {text}")

