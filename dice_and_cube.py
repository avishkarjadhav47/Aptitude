'''
# Cubes & Dice
Cubes & Dice
│
├── Cube Cutting
├── Painted Cubes
|-- Dice
└── Coloured/PaintedDice


==================================================
PART 1 : CUBE CUTTING

A large cube is cut into smaller pieces.

Questions Ask:
 Number of Pieces
 Number of Cuts
 Maximum Pieces
 Minimum Cuts

--------------------------------------------------

# Rule 1 : One-Dimensional Cutting
Cuts = n
Pieces = n + 1

Example:
3 Cuts
Pieces = 4

---------------------

# Reverse Rule
Pieces = n
Cuts = n - 1

Example:
6 Pieces
Cuts = 5

--------------------------------------------------

# Multi-Dimensional Cutting

Length Cuts = L
Breadth Cuts = B
Height Cuts = H

Then:
Total Pieces=(L+1)*(B+1)*(H+1)

Example
L = 5
B = 4
H = 5

Pieces= (6)(5)(6)= 180

--------------------------------------------------

# Maximum Pieces from Given Cuts

Rule:
Distribute cuts as equally as possible.

Example
17 Cuts
17 = 6 + 6 + 5

Pieces= 7 * 7 * 6= 294

Remember:
❌ 15 + 1 + 1
✅ 6 + 6 + 5

--------------------------------------------------

# Minimum Cuts for Given Pieces

Step 1:
Factorize Number

Step 2:
Convert Factors to Cuts

Example
210= 7 * 6 * 5

Cuts= (7-1)+(6-1)+(5-1)= 15


==================================================
PART 2 : PAINTED CUBES

Large cube painted on all 6 faces.
Then cut into equal smaller cubes.

# Step 1
Find n

If:
Total Cubes = n³

Example:
Suppose we have a cube made of 216 small cubes.
How many small cubes are there on one edge(edge is L/B/H)?
216 = 6³

Therefore:
n = 6

--------------------------------------------------

# Master Table

Type                 Formula

3 Faces Painted      8 (Corner Cubes)

2 Faces Painted      12(n-2) (Edge Cubes)

1 Face Painted       6(n-2)² (Face Centre Cubes)

0 Face Painted       (n-2)³ (Internal Cubes)

---------------------

Example:
Cube is made up of total 125 small cubes and painted on all 6 faces.

125 = 5³
n = 5

No Face Painted= (5-2)³= 27

==================================================
PART 3 : DICE

A Dice Has:
6 Faces
12 Edges
8 Vertices

---------------------

Every Face Has:
4 Adjacent Faces
1 Opposite Face

---------------------

Opposite Faces Never Touch Each Other.
Remember:Adjacent ≠ Opposite

---------------------

Adjacent Face Rule:
If a face is seen adjacent to four different faces,
the only unseen face is opposite.


Example:
2 touches:1,3,4,5
Remaining = 6

Therefore:2 ↔ 6

--------------------------------------------------

Common Face Rule:
Two dice positions show:Same Common Face
Surrounding faces change.
Then changed faces become opposite.

---------------------

Example:

Common Face = 3(on both the dice)

First Position:3 touches 2
Second Position:3 touches 5

Therefore:2 ↔ 5

==================================================
PART 4 : COLOURED DICE

Faces contain colours instead of numbers.

Example:
Top = Black
Bottom = Red

Therefore:
Black ↔ Red(Opposite Faces)


Strategy:
Draw Rough Cube
Mark Colours
Identify Opposite Faces

==================================================
'''