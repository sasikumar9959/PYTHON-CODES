s="hello world"
vowels=0
consonants=0
for i in s:
    if i in "aeiou":
        vowels+=1
    elif i.isalpha():
        consonants+=1
print("Vowels:",vowels)
print("Consonants:",consonants)