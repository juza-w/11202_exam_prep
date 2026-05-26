def compute_impedance(r,x):
    return complex(r,x)

z = compute_impedance(100,50)
print(f"{abs(z):.3f}")

#reads a file called values.txt 
filtterd=[]

with open ("values.txt","r") as f:
    data = f.read().splitlines()

start = int(data[0])
stop = int(data[1])
step = int(data[2])
print(f"{start},{stop},{step}")
    
for i in range (start,stop,step):
 print(i)

with open ("output.txt","w") as f:
   f.write("done")
