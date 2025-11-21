# Name:Nikhil Ughade
# Enrollment:0157CS231122
# Batch:Batch - 6 (MTF) 
# Batch Time:  12:10 PM





# 1. Check if number is positive, negative or zero
num = int(input("Enter a number: "))
if num > 0:
    print("Positive");
elif num < 0:
    print("Negative");
else:
    print("Zero");

# 2. Check if number is even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even");
else:
    print("Odd");

# 3.check for a leap year
year=int(input("Enter the Year "));
if((year%4==0 and year%10!=0) or year%400==0):
    print("This year is a leap year");
else:
    print("This year is not a leap year");

# 4. Greatest of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Greatest:", a);
elif b > a:
    print("Greatest:", b);
else:
    print("Both are equal");

# 5. Eligible to vote above or equal 18 -->eligible
age = int(input("Enter age: "));
if age >= 18:
    print("Eligible to vote");
else:
    print("Not eligible");

#6. check for vowel or consonant
ch = input("Enter a character: ").lower();
if ch in "aeiou":     #using membership operator
    print("Vowel");
else:
    print("Consonant");

# 7. Divisible by 5
num = int(input("Enter a number: "));
if num % 5 == 0:
    print("Divisible by 5");
else:
    print("Not divisible by 5");

#8. check for no of digit 1,2,3 digits
num = int(input("Enter a number: "));
if num <= 9:
    print("Single digit");
elif  num <= 99:
    print("Two digit");
else:
    print("More than two digits");

# 9. Pass or fail (passing marks = 40)
marks = int(input("Enter marks: "));
if marks >= 40:
    print("Pass");
else:
    print("Fail");

# 10. Multiple of both 3 and 7
num = int(input("Enter a number: "));
if (num % 3 == 0 and num % 7 == 0):
    print("Multiple of 3 and 7");
else:
    print("Not a multiple of both");

                                           # ladder if and nested if

# 1. Greatest among three numbers
a = int(input("Enter first number: "));
b = int(input("Enter second number: "));
c = int(input("Enter third number: "));
if (a >= b and a >= c):
    print("Greatest:", a);
elif b >= a and b >= c:
    print("Greatest:", b);
else:
    print("Greatest:", c);

# 2. Classify person based on age
age = int(input("Enter age: "));
if age < 13:
    print("Child");
elif age <= 19:
    print("Teenager");
elif age <= 59:
    print("Adult");
else:
    print("Senior");

# 3. Assign grades based on marks
marks = int(input("Enter marks: "));
if (marks >= 90 and marks <= 100):
    print("Grade A");
elif marks >= 75:
    print("Grade B");
elif marks >= 50:
    print("Grade C");
elif marks >= 35:
    print("Grade D");
else:
    print("Fail");

# 4. Type of triangle
a = int(input("Enter side1: "));
b = int(input("Enter side2: "));
c = int(input("Enter side3: "));
if a == b == c:
    print("Equilateral Triangle");
elif a == b or b == c or a == c:
    print("Isosceles Triangle");
else:
    print("Scalene Triangle");

# 5. Character check (uppercase, lowercase, digit, special)
ch = input("Enter a character: ");
if ch.isupper():                  #return true or false
    print("Uppercase");
elif ch.islower():
    print("Lowercase");
elif ch.isdigit():
    print("Digit");
else:
    print("Special symbol");

# 6. Electricity bill calculation
units = int(input("Enter units: "));
if units <= 100:
    bill = units * 5;
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7;
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10;
print("Electricity Bill:", bill);

# 7. Largest of four numbers using nested if
a = int(input("Enter first number: "));
b = int(input("Enter second number: "));
c = int(input("Enter third number: "));
d = int(input("Enter fourth number: "));
if a > b:
    if a > c:
        if a > d:
            largest = a   #since a is greater than b,c,d
        else:
            largest = d   #since a greater that b,c but smaller that d
    else:
        if c > d:
            largest = c   #since c is greater that a,c and indirectly by b
        else:
            largest = d   #since d is grater than c and indirectly from a,b
else:
    if b > c:
        if b > d:
            largest = b  # since b is greatest
        else:
            largest = d    #since a greater that b,c but smaller that d
    else:
        if c > d:
            largest = c   #since c greater than d and  greater that a,b indirectly 
        else:
            largest = d   #since d is greater than all
print("Largest:", largest);


# 8. Check if year is century and leap year
year = int(input("Enter year: "));
if year % 100 == 0:
    print("Century Year");
    if (year % 400 == 0):
        print("Leap Year");
    else:
        print("Not Leap Year");
else:
    print("Not a Century Year");

# 9. Classify BMI
bmi = float(input("Enter BMI value: "));
if bmi < 18.5:
    print("Underweight");
elif bmi < 25:
    print("Normal");
elif bmi < 30:
    print("Overweight");
else:
    print("Obese");


# 10. Smallest among three using nested if
a = int(input("Enter first number: "));
b = int(input("Enter second number: "));
c = int(input("Enter third number: "));
if a < b:
    if a < c:
        smallest = a;
    else:
        smallest = c;
else:
    if b < c:
        smallest = b;
    else:
        smallest = c;
print("Smallest:", smallest);



                                #For Loop Problems

# 1. Armstrong numbers between 100 and 999 
for num in range(100, 1000):
    temp = num
    sum_cubes = 0
    while temp > 0:
        digit = temp % 10
        sum_cubes += digit ** 3
        temp //= 10
    if sum_cubes == num:
        print(num)



# 2. First n prime numbers
n = int(input("Enter how many prime numbers to print: "))
count = 0
num = 2
while count < n:
    prime = True
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            prime = False
            break
    if prime:
        print(num, end=" ");
        count += 1
    num += 1
print()


# 3. Numbers 1–500 divisible by 3, sum of digits <= limit
for i in range(1, 501):
    if i % 3 == 0:
        s = 0
        temp = i
        while temp > 0:
            s += temp % 10
            temp //= 10
        if s <= 10:
            print(i);



# 4. Pyramid of stars
n = int(input("Enter height: "));
for i in range(1, n + 1):
    print(' ' * (n - i) + '* ' * i);


# 5. Pangram check
s = input("Enter a string: ").lower();
alpha = "abcdefghijklmnopqrstuvwxyz"
found = True
for ch in alpha:
    if ch not in s:
        found = False
        break
if found:
    print("Pangram");
else:
    print("Not Pangram");


# 6. Twin primes up to n
n = int(input("Enter the upper limit for twin primes: "));
for num in range(2, n):
    prime1 = True;
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            prime1 = False;
            break
    prime2 = True
    for j in range(2, int((num+2)**0.5)+1):
        if (num+2) % j == 0:
            prime2 = False;
            break;
    if prime1 and prime2 and num+2 <= n:
        print(num, num+2);


# 7. Harshad number check
n = int(input("Enter number: "));
sum_digits = 0;
temp = n;
for i in str(n):
    sum_digits += int(i)
if n % sum_digits == 0:
    print("Harshad Number");
else:
    print("Not a Harshad Number");

# 8. Pascal’s Triangle

# 9. Sum of squares series
n = int(input("Enter n for sum of squares: "));
s = 0;
for i in range(1, n+1):
    s += i*i;
print("Sum:", s);


# 10. Strong number check
num = int(input("Enter number to check Strong: "));
s = 0;
temp = num;
while temp > 0:
    d = temp % 10
    f = 1
    for i in range(1, d+1):
        f *= i
    s += f;
    temp //= 10;
if s == num:
    print("Strong Number");
else:
    print("Not Strong Number");


                                            # while loop


# 1.check if the given no is prime after it has been reversed
n = int(input("Enter number: "))
rev = 0
temp = n
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

if rev < 2:
    print("Is prime:", False)
else:
    prime = True
    for i in range(2, rev):  # simpler direct loop until rev-1
        if rev % i == 0:
            prime = False
            break
    print("Reverse:", rev)
    print("Is prime:", prime)


#2. Accept Numbers Until Digit Sum > 100
total_sum = 0;
while total_sum <= 100:
    num = int(input("Enter number: "));
    temp = num;
    s = 0;
    while temp > 0:
        s += temp % 10;
        temp //= 10;
    total_sum += s;
print("Sum of digits exceeded 100:", total_sum);

# 3. Duck Number Check 
n = int(input("Enter number: "));
has_zero = False;
temp = n;
while temp > 0:              #loop to get number divisble by 10 
    if temp % 10 == 0:
        has_zero = True;
    temp //= 10;
if has_zero and str(n)[0] != '0':     #checking if fisrt digit is not zero
    print("Duck number");
else:
    print("Not a Duck number");

# 5. Largest Prime Factor for given no
n = int(input("Enter number: "))
i = 2
largest = 1
while i <= n:
    if n % i == 0:
        largest = i
        n //= i
    else:
        i += 1
print("Largest prime factor:", largest)

# 4. Happy Number Check 
n = int(input("Enter number: "));
while n != 1 and n != 4:
    s = 0;
    temp = n;
    while temp > 0:
        digit = temp % 10;
        s += digit * digit;
        temp //= 10;
    n = s;
if n == 1:
    print("Happy number");
else:
    print("Not a happy number");

# 6. Repeated String Input Until Palindrome
while True:
    s = input("Enter string: ");
    if s == s[::-1]:                 #check for original string and revesre string
        print("Palindrome entered:", s);
        break;
    print("Not a palindrome");

# 7. Compute Digital Root
n = int(input("Enter number: "));
while n >= 10:                      #checks for single digit
    temp = n;
    s = 0;
    while temp > 0:                 #do digit sum using loop
        s += temp % 10;
        temp //= 10;
    n = s;
print("Single digit:", n);

# 8. generate a Collatz sequence for a given number
n = int(input("Enter number: "))
print(n)
while n != 1:
    if n % 2 == 0:          #n-->even-> divide by 2
        n //= 2
    else:
        n = (3 * n) + 1     #n->odd->(3 * n) + 1
    print(n)

# 9.check for Kaprekar number
n = int(input("Enter number: "));
sq = str(n * n);
l = len(sq) // 2;  # taking half length of the square string
x = sq[:-l];  # left part of number
y = sq[-l:];  # right part of number
if int(x) + int(y) == n:
    print("Kaprekar number");
else:
    print("Not a Kaprekar number");


#10.atm stimulation with continuse flow until exit from user
balance = 0;
while True:
    print("1. Check Balance");
    print("2. Deposit");
    print("3. Withdraw");
    print("4. Exit");
    choice = int(input("Enter your choice from above : "));

    match choice:
        case 1:
            print("Balance:", balance);
        case 2:
            amount = int(input("Enter amount to deposit in bank: "));
            balance += amount
            print("Deposited.")
        case 3:
            amount = int(input("Enter amount to withdraw from bank: "));
            if amount <= balance:
                balance -= amount
                print("Withdrawn.")
            else:
                print("Insufficient balance in your account");
        case 4:
            break;
