print("welcome to loops")

# Print numbers from 1 to 10 using a loop.
for i in range(1,11):
    print(i,end='')


# Print all even numbers between 1 and 50.
for i in range(1,51):
    if i%2==0:
        print(i)
    else:
        print("odd")


# Print the multiplication table of a given number.
for i in range(1,11):
    print(3*i)


# Calculate the sum of first N natural numbers.
sum=0
for i in range(10):
    sum+=i
print(sum)


# Count how many vowels are in a given string.
name=input("enter name:")
count=0
vowels="aeiou"
for char in name:
    if char in vowels:
        count+=1
        print(count) 


# Print all characters of a string in reverse order using a loop.
name="gani"
# print(name[::-1])
rev=""
for char in name:
    rev=char+rev
    print(rev)


# Find the factorial of a given number using a loop.
fact=1
for i in range(5):
    if i==0:   
        continue
    fact*=i
print(fact)

# Print the first N Fibonacci numbers. each number is sum of previous two number.
n=7
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b


# Check if a given number is prime using a loop. .....1 and itself  and.... composite=more divisor
n=6
if n<=1:
    print(n,"is not prime")
else:
    is_prime=True
    for i in range(2,n):
        if n%i==0:
           is_prime=False
           break
    if is_prime:
        print("prime")
    else:
        print("not prime")


# Reverse a number using a loop (e.g., 123 → 321).
num=123
rev=0
while num>0:
    digit=num%10
    rev=rev*10+digit
    num//=10
print(rev)


# Find the sum of digits of a number.
num=123
sum=0
while num>0:
    digit=num%10
    sum+=digit
    num//=10
print(sum)


# Print a triangle pattern:
for i in range(1,5):
    print("*"*i)


# Print a multiplication table (1–10) in grid format.
for i in range(1,11):
    for j in range(1,11):
        print(f"{i}x{j}={i*j}")

# Check if a number is Armstrong (e.g., 153 → 1³+5³+3³=153).
num=15
temp_num=num
sum=0
length=len(str(num))
while num>0:
    digit=num%10
    sum+=digit**length  
    num//=10
print(sum)
if sum==temp_num:
    print("armstrong")
else:
    print("not")


# Print all palindrome numbers between 1–500.  121....same read as reverse 121.

for num in range(1,501):
    rev=0
    temp=num
    while temp>0:
      digit=temp%10
      rev=rev*10+digit
      temp//=10
    if rev==num:
        print(num,end=" ")

# Find the LCM of two numbers using a loop. 
a=12
b=18
lcm=max(a,b)
while True:
    if lcm%a==0 and lcm%b==0:
        print(lcm)
        break
    lcm+=1



primes = []
for num in range(2, 101):   # start from 2 (1 is not prime)
    is_prime = True
    for i in range(2, num):  # check divisibility
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
         primes.append(num)

print("Prime numbers between 1 and 100:")
print(primes)


arr = [12, 45, 2, 67, 33, 89, 5]
# assume first element as both min and max
smallest = arr[0]
largest = arr[0]
for i in arr:   # loop through list
    if i < smallest:
        smallest = i
    if i > largest:
        largest = i
print("Smallest element:", smallest)
print("Largest element:", largest)









