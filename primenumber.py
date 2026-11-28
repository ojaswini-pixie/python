number = int(input("Enter a number: "))
is_prime = number > 1
for i in range(2, int(number ** 0.5) + 1):
 if number % i == 0:
 is_prime = False
 break
print("Prime" if is_prime else "Not prime")
