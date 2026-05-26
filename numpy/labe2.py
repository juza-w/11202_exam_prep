import numpy as np

def calculate_coeff():

    A = np.array([[2,1,0,0,0],
                    [1,2,1,0,0],
                    [0,1,2,1,0],
                    [0,0,1,2,1],
                    [0,0,0,1,2]])
    B = np.array([[1],
                     [1],
                     [1],
                     [1],
                     [1]])

    #solve x for A*x = B
    x1 = np.linalg.solve(A,B)
    x2 = np.linalg.inv(A)@B

    print(x1)
    print(x2)


if __name__ == "__main__":
    calculate_coeff()