text = input("Enter a word or sentence: ").lower()
count = 0
for character in text:
 if character in "aeiou":
 count += 1
print("Vowels:", count)
