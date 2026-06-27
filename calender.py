'''
# Calendar

Given a Date
→ Find the Day

Example:
15 Aug 1947 → Friday

===================================================

# Types of Years

## Ordinary Year

Days = 365
365 = 52 Weeks + 1 Day
Odd Days = 1

--------------------------------------------------

## Leap Year

Days = 366
366 = 52 Weeks + 2 Days
Odd Days = 2

-----------------------

# Leap Year Rules

### Normal Leap Year
Year divisible by 4
→ Leap Year


### Century Leap Year
Year divisible by 100
Leap only if divisible by 400

===================================================

# Odd Days

Definition:
Days left after removing complete weeks.

Formula(Odd Days) = Total Days mod 7

Possible Odd Days:
0 → Sunday
1 → Monday
2 → Tuesday
3 → Wednesday
4 → Thursday
5 → Friday
6 → Saturday

-----------------------

# Odd Days in Century

100 Years → 5 Odd Days
200 Years → 3 Odd Days
300 Years → 1 Odd Day
400 Years → 0 Odd Days

Important:
Every 400 years
Calendar Repeats

-----------------------

# Month-wise Odd Days

Month      Days     Odd Days

Jan         31         3
Feb(Ord)    28         0
Feb(Leap)   29         1
Mar         31         3
Apr         30         2
May         31         3
Jun         30         2
Jul         31         3
Aug         31         3
Sep         30         2
Oct         31         3
Nov         30         2
Dec         31         3

===================================================

# Standard Method

Step 1:
Find Odd Days from Complete Years
↓
Step 2:
Add Odd Days from Months
↓
Step 3:
Add Date
↓
Step 4:
Take Mod 7
↓
Step 5:
Find Day=(Year Odd Days + Month Odd Days + Date) mod 7

===================================================

# Day Mapping
0 → Sunday
1 → Monday
2 → Tuesday
3 → Wednesday
4 → Thursday
5 → Friday
6 → Saturday

===================================================

# Reference Date
1 January 2000 = Saturday
Useful for shortcut calculations.

===================================================

'''