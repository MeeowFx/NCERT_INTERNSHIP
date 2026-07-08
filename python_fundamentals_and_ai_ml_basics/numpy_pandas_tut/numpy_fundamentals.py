"""
Task 04 - Part A: NumPy Fundamentals (40 Marks)
=================================================

How to read this file
----------------------
Each section starts at "beginner" level (what/why, as if you've never seen
NumPy) and climbs to more advanced usage by the end of that same section.
Run it top to bottom:

    python3 part_a_numpy_fundamentals.py

Every section prints its own output so you can see exactly what each line
of code actually produces, instead of just reading code and imagining it.
"""

import time
import numpy as np


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# 1. Creating NumPy arrays (1D and multi-dimensional)
# ---------------------------------------------------------------------------
section("1. Creating arrays")

# Beginner level: NumPy's core object is the "ndarray" (n-dimensional array).
# The simplest way to make one is np.array() on a normal Python list.
arr_1d = np.array([10, 20, 30, 40, 50])
print("1D array from a list        :", arr_1d)
print("  dtype  :", arr_1d.dtype)   # NumPy infers int64 automatically
print("  shape  :", arr_1d.shape)  # (5,)  -> 5 elements, 1 axis

# A "2D" array is just a list of lists - think of it as rows and columns,
# like a spreadsheet or a small table.
arr_2d = np.array([[1, 2, 3],
                    [4, 5, 6]])
print("\n2D array (2 rows x 3 cols)  :\n", arr_2d)
print("  shape  :", arr_2d.shape)  # (2, 3)
print("  ndim   :", arr_2d.ndim)   # 2 axes

# Intermediate: you rarely type out every number by hand. NumPy has
# built-in constructors for common patterns.
zeros = np.zeros((2, 3))          # a 2x3 grid of 0.0, useful as a blank canvas
ones = np.ones((3,))              # three 1.0's
ranged = np.arange(0, 10, 2)      # like Python's range(), but returns an array
evenly_spaced = np.linspace(0, 1, 5)   # 5 numbers evenly spaced between 0 and 1
identity = np.eye(3)              # 3x3 identity matrix (1's on the diagonal)

print("\nnp.zeros((2,3)) :\n", zeros)
print("np.ones((3,))   :", ones)
print("np.arange(0,10,2):", ranged)
print("np.linspace(0,1,5):", evenly_spaced)
print("np.eye(3) (identity matrix):\n", identity)

# Advanced: random arrays with a fixed seed (seed = reproducible "randomness",
# essential for anything you want a teammate/marker to be able to re-run and
# get the exact same numbers back).
rng = np.random.default_rng(seed=42)
random_ints = rng.integers(low=0, high=100, size=(2, 4))
print("\nSeeded random 2x4 int array (reproducible):\n", random_ints)


# ---------------------------------------------------------------------------
# 2. Indexing, slicing, reshaping, and maths
# ---------------------------------------------------------------------------
section("2. Indexing, slicing, reshaping, mathematical operations")

grid = np.arange(1, 13).reshape(3, 4)   # numbers 1..12 arranged as 3 rows x 4 cols
print("Base grid (3x4):\n", grid)

# Beginner: indexing a single element - [row, column]
print("\nSingle element grid[1, 2] :", grid[1, 2])   # row index 1, col index 2

# Slicing: [start:stop] grabs a range, just like Python lists, but with a
# comma to separate rows from columns.
print("First 2 rows              :\n", grid[:2])
print("Column 1 (all rows)       :", grid[:, 1])
print("Sub-block rows0-1,cols1-2 :\n", grid[0:2, 1:3])

# Reshaping: same data, different "shape" - doesn't copy or reorder values,
# it just changes how the flat sequence of numbers is laid out into axes.
flat = grid.flatten()
print("\nFlattened back to 1D      :", flat)
reshaped = flat.reshape(2, 6)
print("Reshaped to 2x6           :\n", reshaped)

# Mathematical operations: apply to every element at once ("elementwise").
print("\ngrid + 10                 :\n", grid + 10)
print("grid * 2                  :\n", grid * 2)
print("grid squared              :\n", grid ** 2)

# Advanced: boolean masking - selecting elements that satisfy a condition,
# without writing a for-loop.
mask = grid % 2 == 0
print("\nBoolean mask (even?)      :\n", mask)
print("Only the even numbers     :", grid[mask])


# ---------------------------------------------------------------------------
# 3. Broadcasting
# ---------------------------------------------------------------------------
section("3. Broadcasting")

# Beginner: broadcasting is NumPy's rule for combining arrays of DIFFERENT
# shapes without you manually looping or duplicating data. The smaller array
# is conceptually "stretched" to match the bigger one.
row = np.array([1, 2, 3, 4])          # shape (4,)
matrix = np.arange(1, 13).reshape(3, 4)  # shape (3, 4)

print("matrix:\n", matrix)
print("row   :", row)
print("matrix + row (row is added to EVERY row of matrix):\n", matrix + row)

# Why it matters: without broadcasting you'd manually write a loop like
#   for i in range(matrix.shape[0]):
#       result[i] = matrix[i] + row
# Broadcasting does this in optimized C code under the hood - faster to run,
# and shorter/clearer to write.

# Advanced example: a column vector (3,1) broadcast against a row (1,4)
# produces a full (3,4) matrix - this is how you'd build e.g. a distance
# table or an outer-product-like grid with zero explicit looping.
col = np.array([[10], [20], [30]])    # shape (3, 1)
print("\ncol (3x1):\n", col)
print("row (1x4) broadcast against col (3x1) -> (3x4):\n", col + row)


# ---------------------------------------------------------------------------
# 4. Vectorized operations vs traditional loops
# ---------------------------------------------------------------------------
section("4. Vectorized operations vs. Python loops (speed comparison)")

# Beginner: a "vectorized" operation is one applied to a whole array at once
# (as above), instead of writing a manual for-loop over each element.
n = 2_000_000
big_list = list(range(n))
big_array = np.arange(n)

# --- traditional pure-Python loop ---
start = time.perf_counter()
squared_loop = [x * x for x in big_list]
loop_time = time.perf_counter() - start

# --- vectorized NumPy operation ---
start = time.perf_counter()
squared_vec = big_array ** 2
vector_time = time.perf_counter() - start

print(f"Pure-Python loop time  : {loop_time:.4f} sec")
print(f"NumPy vectorized time  : {vector_time:.4f} sec")
print(f"Speedup                : {loop_time / vector_time:,.1f}x faster")
print(
    "\nWhy: the Python loop pays interpreter overhead per element; NumPy "
    "pushes the whole operation down into pre-compiled C loops operating on "
    "contiguous memory, so there's effectively one 'instruction', not "
    f"{n:,} of them."
)


# ---------------------------------------------------------------------------
# 5. Linear algebra: dot product, matrix multiplication, transpose, inverse
# ---------------------------------------------------------------------------
section("5. Linear algebra operations")

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Beginner: dot product of two 1D vectors -> a single number
# (1*4 + 2*5 + 3*6)
print("Vector a:", a, " Vector b:", b)
print("Dot product a . b        :", np.dot(a, b))

# Matrix multiplication: combining two 2D matrices. Note this is NOT the
# same as elementwise `*` - it follows the rows-by-columns rule from
# linear algebra.
m1 = np.array([[1, 2],
               [3, 4]])
m2 = np.array([[5, 6],
               [7, 8]])
print("\nMatrix m1:\n", m1)
print("Matrix m2:\n", m2)
print("Elementwise m1 * m2 (different from matmul!):\n", m1 * m2)
print("Matrix multiplication m1 @ m2:\n", m1 @ m2)          # same as np.matmul(m1, m2)

# Transpose: flip rows <-> columns.
print("\nTranspose of m1 (m1.T):\n", m1.T)

# Advanced: matrix inverse - only defined for square matrices whose
# determinant isn't zero. m1 @ inverse(m1) should give back (approximately)
# the identity matrix.
det = np.linalg.det(m1)
print("\nDeterminant of m1        :", det)
if det != 0:
    inv = np.linalg.inv(m1)
    print("Inverse of m1:\n", inv)
    print("m1 @ inverse(m1)  (should be ~identity):\n", np.round(m1 @ inv, 10))
else:
    print("m1 has no inverse (determinant is 0).")

print(
    "\nDone. All Part A requirements demonstrated: array creation, "
    "indexing/slicing/reshaping/math, broadcasting, vectorization vs loops, "
    "and linear algebra (dot, matmul, transpose, inverse)."
)
