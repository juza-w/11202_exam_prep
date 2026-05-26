import numpy as np


def vector_and_matrix_multiplication():
    # Define vectors
    v1 = np.array([1, 2, 3]
                  [1, 0, 1]
                  [3, 1, 3])
    v2 = np.array([5, 3, 3])

    # Perform vector-matrix multiplication
    r1 = np.dot(v1, v2)  # dot product
    r2 = np.cross(v1, v2)  # cross product

    return


def calculate_coefficient():
    # Define vectors
    v1 = np.array([[1, 2, 3],
                   [1, 0, 1],
                   [3, 1, 3]])
    v2 = np.array([5, 3, 3])

    #calculate x when v1*x = v2
    x1 = np.linalg.solve(v1,v2)#solves linear system
    x2 = np.linalg.inv(v1) @ v2
    #calculates inverse of a and multiply it by b   return
    print(x1)
    print(x2)
if __name__ == "__main__":
    calculate_coefficient()
    vector_and_matrix_multiplication()