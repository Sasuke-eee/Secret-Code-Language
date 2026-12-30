import string
import random as rand


a= string.ascii_lowercase
# print(a)

word= input("Enter the word:")

if len(word)>=3:
    a1= rand.choices(a,k=3)
    a2=rand.choices(a,k=3)
    print(f"{''.join(a1)}{word[1:] + word[0]}{''.join(a2)}")

else:
    print(word[-1::-1])


