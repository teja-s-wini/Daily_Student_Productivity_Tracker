#date and time
from datetime import datetime

name=input("Enter user name:")
if not name.isalpha():
    print("Invalid name!")
    exit()

age=int(input("Enter the age:"))
if age<=0:
    print("""Invalid Age!
          give the correct age""")
    exit()

print(f"Welcome, Good Morning {name}")

current_year=datetime.now().year
print("The year the user will turn 60")

new=60-age
year=current_year+new



print(year)


print("The age of the user when he is in year?")

year_new=int(input("Enter the year in 200? format:"))
if year_new<=0:
    print("Invalid year!")
    exit()

curr_age=current_year-year_new
if curr_age<=0:
    print("Not born ")
    exit()
print(curr_age)




#fizzBuzz game

for i in range(1,51):
    if i%3==0 and i%5==0:
        print("FizBuzz")
    elif i%3==0:
        print("Fizz")
    elif i%5==0:
        print("buzz")
    else:
        print(i)



#guess the number
import random

secret=random.randint(1,100)


while True:
    guess=int(input("Enter the num:"))

    if guess==0 or guess<0 or guess>100:
        print("oops ! wrong num")
        exit()

    elif guess<secret:
        print("Too low! level up")
        print(guess-secret)
    elif guess>secret:
        print("Too high ! level down")
        print(secret-guess)
    else:
         print("Number found")
         print(guess,"=",secret)
         break

print("The secret number is:",secret)




#strings
sentence=input("Enter any word:")

vowels="aeiou"
vowel_count=0
cons_count=0

for ch in sentence:
    if ch in vowels:
        vowel_count+=1
    else:
        cons_count+=1

print("Vowel count",vowel_count)
print("Consonant count",cons_count)





name="teju ae u okay"
new=name.split(" ")
print(new)

sentence = "I love python"
new=sentence.split(" ")
print(new[1])

sentence = "Python is very powerful"
new=sentence.split(" ")
print(new[-1:])



name = "Teju Kumar"
new=name.split(" ")
print(new[::-1])

filename = "resume.pdf"
new=filename.split(".")
print(new[1])

name="Tejaswini Shanmugasundaram"
new=name.split(" ")
print(new[0][0],".",new[1][0])

new="madam"

vowel="aeiou"
vowel_count=0

for n in new:
    if n in vowel:
        vowel_count+=1
    else:
        pass

print(vowel_count)
new1=new.split(" ")
print(len(new1))
hey=new1[::-1]
ten=" ".join(hey)
print(ten)

kin=new.lower().strip()
if kin==kin[::-1]:
    print("palindrome")
else:
    print("not palindrome")




#LISTS AND TUPLES

marks = [78, 45, 12, 89, 34, 56, 91, 33,34]

print(max(marks))
print(min(marks))
total=sum(marks)
print(total)
print(total/9)
print(len(marks))

count=0
passed=[]
for i in marks:
    if i>=35:
        count+=1
        passed.append(i)
    else:
        pass

print(count)
print(passed)

#comprehension

count = len([i for i in marks if i >= 35])
print(count)


sentence=['i','am','angry']
sent=[ch.upper() for ch in sentence]
print(sent)



numbers = [1, 2, 3, 4, 5, 6, 7]
odd_count=0
even=0

for i in numbers:
    if i%2!=0:
        
        odd_count+=1
    else:
        even+=1

print(odd_count)
print(even)




numbers = [1, 2, 3, 4, 5, 6]
even=[]
odd=[]

for i in numbers:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)

print(even)
print(odd)


name=["python","is", "easy"]

new="-".join(name)
print(new)




name="tejaswini"
print(name[-1])
print(len(name))

print(name[3:])
print(name[:-1])



print("My name is %s"% name)
print("my name is {}".format(name))

print(f"My name is {name} , and ur name is {name}")


nua="Hi"
ji=["hello","deepy"]

new="-".join(ji)
print(new)


#sets and dictionaries

paragraph = "I always Find Python is easy and i also find python simple i look forward to learn it well"
para=paragraph.upper()
new1=para.split(" ")
hey=set(new1)
print(hey)


frequency={}

for name in new1:
    if name in frequency:
        frequency[name]+=1
        
    else:
        frequency[name]=1

print(frequency)



for key,values in frequency.items():
    if values==3:
        print(key)


