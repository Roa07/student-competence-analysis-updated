"""
Example: Student-written Python code with advanced issues
Task: Implement matrix multiplication with NumPy,
but student attempts a manual implementation.

Issues:
1. Algorithm is O(n^3) and not optimized (inefficient for large matrices).
2. Incorrect handling of non-square matrices.
3. No error handling for dimension mismatches.
4. Misuse of NumPy (not leveraging vectorization).
"""

import numpy as np

def matrix_multiply(A, B):
    # Student assumes square matrices
    n = len(A)
    result = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += A[i][k] * B[k][j]
    return result


# ----------------------
# Test Cases
# ----------------------

# Case 1: 2x3 × 3x2 multiplication (valid but not square)
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])

print("Case 1: 2x3 × 3x2")
print("Student output:")
print(matrix_multiply(A, B))   # Will raise IndexError (wrong assumption about shapes)

print("Expected output:")
print(np.dot(A, B))            # Should be a valid 2x2 result


# Case 2: Square multiplication (works but inefficient)
C = np.array([[1, 2],
              [3, 4]])

D = np.array([[5, 6],
              [7, 8]])

print("\nCase 2: 2x2 × 2x2")
print("Student output:")
print(matrix_multiply(C, D))   # Produces correct result (but inefficient)

print("Expected output:")
print(np.dot(C, D))            # Same result, but faster with NumPy
