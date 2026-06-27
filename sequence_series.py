'''

# Sequence & Series


A Sequence/Series is a Pattern.

Your Task:
 Find Missing Term
 Find Next Term
 Find Wrong Term
 Find Position/Rank
 Count Occurrences
 Identify Pattern Rule

--------------------------

Sequence & Series
│
├── Number Based Sequence
├── Ranking Sequence
├── Time Sequence
├── Alphabet Sequence
│
├── Number Series
├── Alphabet Series
├── Alpha-Numeric Series
└── Continuous Pattern Series

==================================================
PART A1 : NUMBER BASED SEQUENCE

## Objective
Count occurrences satisfying conditions.

Typical Questions:
• How many 5s are there?
• How many numbers satisfy a condition?
• Find position of a digit.
• Count occurrences.

Example:
How many 5s are immediately preceded by
3 or 4 but not followed by 8 or 9?

Approach:
1. Check previous digit.
2. Check next digit.
3. Count valid cases.


Common Keywords:
Preceded By
Followed By
Immediately Before
Immediately After
Divisible By
Adjacent Numbers

==================================================
PART A2 : RANKING SEQUENCE

## Formula 1

Given:
Total Persons = N
Position from Left = M

Then:
Position from Right= N + 1 - M

--------------------------------------------------

## Formula 2

Given:
Total Persons = N
Position from Right = M

Then:
Position from Left= N + 1 - M

--------------------------------------------------

## Formula 3

People Between Two Persons

If:
Total Persons = N
A is Mth from Left
B is Pth from Right

Then:
People Between= N - (M + P)

--------------------------------------------------

## Formula 4

Middle Position
If N is Odd:
Middle Position= (N + 1)/2

If N is Even:
Middle position=N/2

==================================================
PART A3 : TIME SEQUENCE


## Objective
Arrange events according to time.

Typical Questions
• Before/After Dates
• Birthdays
• Bus/Train Timings
• Event Order

Bus Questions
Bus leaves every 30 minutes.
Times:
9:05
9:35
10:05
10:35

Find:
Next Bus
Previous Bus
Current Time

==================================================
PART 4 : ALPHABET SEQUENCE

Exactly same as Number Sequence.
Replace:
A=1
B=2
...
Z=26

Common Operations
Swap Positions
Reverse Positions
Count Letters
Letter Ranking

==================================================
==================================================
PART B1 : NUMBER SERIES

## Most Important Topic

Questions:
Find Missing Term
Find Next Term
Find Wrong Term

----------------------------

# Pattern 1 : Increasing Difference

Example:
16 15 28 45 66 91

Differences:
-1
+13
+17
+21
+25

Observe:
Difference itself follows pattern.

----------------------------

# Pattern 2 : Alternate Operations

Example:
2 5 9 19 37 ?

Pattern:
*2 +1
*2 -1
*2 +1
*2 -1

----------------------------

# Pattern 3 : Squares

Examples:
1 4 9 16 25

Pattern:
n²

----------------------------

# Pattern 4 : Cubes

Examples:
1 8 27 64 125

Pattern:
n³

--------------------------

# Pattern 5 : Prime Numbers

Examples:
2 3 5 7 11 13

Pattern:
Prime Numbers

--------------------------

# Pattern 6 : Fibonacci Series

Examples:
1 1 2 3 5 8 13

Rule:
Next Term= Sum of Previous Two Terms

---------------------------

# Pattern 7 : Power Pattern

Example:
4 8 28 80 244 ?

Check:
3¹+1
3²-1
3³+1
3⁴-1
3⁵+1

----------------------------

# Pattern 8 : n³ - n Pattern

Example:
0 6 24 60 120 210

Rule:n³ - n

Check:
1³-1 = 0
2³-2 = 6
3³-3 = 24

---------------------------

# Pattern 9 : Two Series Mixed

Example:
4 6 12 14 28 30 ?

Separate:

Series 1:
4 12 28 ?

Series 2:
6 14 30 ?

Solve separately.

--------------------------

# Pattern 10 : Alternate Series

Example:
1 3 3 7 6 13 10 21 ?

Odd Positions:1 3 6 10

Difference:+2 +3 +4

Next:+5

Answer:15

--------------------------

Pattern 11 : WRONG TERM QUESTIONS

## Strategy

Step 1:
Identify pattern.

Step 2:
Check every term.

Step 3:
Find term breaking pattern.



Example
28 63 124 215 342 511

Check:
3³ + 1 = 28
4³ - 1 = 63
5³ - 1 = 124
6³ - 1 = 215
7³ - 1 = 342
8³ - 1 = 511

Term violating pattern= Wrong Term

--------------------------------------------------
MOST COMMON PATTERNS

Pattern                    Example

Increasing Difference      +2,+4,+6
Odd Numbers                +1,+3,+5
Even Numbers               +2,+4,+6
Squares                    n²
Cubes                      n³
Prime Numbers              2,3,5,7
Fibonacci                  Sum of previous two
Alternate Series           Odd/Even positions
Multiply + Add             *2+1
Multiply - Subtract        *3-2
Power Series               aⁿ
Mixed Series               Two patterns together


==================================================
PART 6 : ALPHABET SERIES


Pattern is formed using letters instead of numbers.

Remember:
A=1, B=2, C=3, ..., Z=26

-------------------------

Types of Patterns

1. Consecutive Letters
A C E G ?

Answer = I
(+2 pattern)

-----------------------------

2. Reverse Order
Z X V T ?

Answer = R
(-2 pattern)

-----------------------------

3. Alternate Letters

A D C F E H ?
Separate:

A C E G
D F H J
Answer = J

-----------------------------

4. Position Based

A = 1
D = 4
G = 7
J = 10

Difference = +3

------------------------------

Common Checks:
Alphabet Position
Forward Shift
Backward Shift
Alternate Pattern
Reverse Alphabet

==================================================
PART 7 : ALPHA-NUMERIC SERIES


Combination of:
Letters + Numbers + Symbols

Example:
A 1 B 2 C 3 D 4

----------------------------

Common Questions

✓ Find Missing Element
✓ Count Elements
✓ Position of Element
✓ Odd One Out

-----------------------------

Example
A 2 C 4 E 6 G ?

Pattern:
Letter +2
Number +2

Answer:
8

-----------------------------

Example
A1 B2 C3 D4 E5

Question:
How many letters are immediately followed by numbers?

Approach:
Check pair-wise.

------------------------------

Most Common Operations

✓ Counting
✓ Position Finding
✓ Rearrangement
✓ Coding-Decoding Style Questions

==================================================
PART 8 : CONTINUOUS PATTERN SERIES

A long continuous string containing:
Letters
Numbers
Symbols

Example:
A3#B5@C7$D9%E2

-------------------------------

Question Types

1. Counting Questions
How many numbers are immediately
followed by symbols?

--------------------------------

2. Position Questions
Which element is 8th from left?

--------------------------------

3. Conditional Counting
How many letters are preceded by
a number and followed by a symbol?

---------------------------------

4. Replacement Questions

Replace:
A → 1
B → 2
Then answer questions.

-------------------------------

Solving Strategy

Step 1:
Read condition carefully.
|
Step 2:
Check Left Element.
|
Step 3:
Check Right Element.
|
Step 4:
Count valid cases only.

-------------------------------

Keywords:
Immediately Before
Immediately After
Preceded By
Followed By
Not Followed By
Both Sides
Adjacent
==================================================
'''