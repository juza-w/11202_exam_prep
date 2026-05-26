#display my email address
if __name__ == "__main__":
 print("juza.watanabe@student.manchester.ac.uk")

 name = "Justin"
 print(f"{name} so cute")

 v= 3.14582
print(f"{v:.3f}")


numbers = [5,2,8,1,9,3]
filttered = []

for n in numbers:
 if n > 4:
  filttered.append(n)

print(filttered)


text = "Hello\n World\n"
print(text.split("\n"))
print(text.splitlines())


import numpy as np
result = []
array1 = np.array([1,2,3,4])
array2 = np.array([1.1,2.2,3.3,4.4])
result = array1 * array2

print(result)

import polar as pl
