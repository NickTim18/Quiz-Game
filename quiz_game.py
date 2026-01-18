#Quiz Game

score = 0

space = '-'

print("Quiz Game: ")

print("\nWhich planet is the largest in our Solar System? ")
print(space * 30)

print("A) Earth")
print("B) Mars")
print("C) Jupiter")
print("D) Venus")

while True:
    answer = input("Your answer: ").strip().upper()

    if answer == 'A':
        break

    elif answer == 'B':
        break

    elif answer == 'C':
        score += 1

        break

    elif answer == 'D':
        break

    else:
        print("Come on dude... you have only 4 options")




print("\nHow many bits are in one byte? ")
print(space * 30)

print("A) 4")
print("B) 6")
print("C) 8")
print("D) 16")

while True:
    answer = input("Your answer: ").strip().upper()

    if answer == 'A':
        break

    elif answer == 'B':
        break

    elif answer == 'C':
        score += 1

        break

    elif answer == 'D':
        break

    else:
        print("Come on dude... you have only 4 options")



print("\nWho wrote the novel “1984”? ")
print(space * 30)

print("A) Aldous Huxley")
print("B) George Orwell")
print("C) Ray Bradbury")
print("D) Fyodor Dostoevsky")

while True:
    answer = input("Your answer: ").strip().upper()

    if answer == 'A':
        break

    elif answer == 'B':
        score += 1
        break

    elif answer == 'C':
        break

    elif answer == 'D':
        break

    else:
        print("Come on dude... you have only 4 options")


print("\nWhich programming language is used to style web pages? ")
print(space * 30)

print("A) HTML")
print("B) Python")
print("C) Java")
print("D) CSS")

while True:
    answer = input("Your answer: ").strip().upper()

    if answer == 'A':
        break

    elif answer == 'B':
        break

    elif answer == 'C':
        break

    elif answer == 'D':
        score += 1
        break

    else:
        print("Come on dude... you have only 4 options")



print("\nWhich country is considered the birthplace of chess (in its early form)? ")
print(space * 30)

print("A) China")
print("B) Persia")
print("C) India")
print("D) Egypt")

while True:
    answer = input("Your answer: ").strip().upper()

    if answer == 'A':
        break

    elif answer == 'B':
        break

    elif answer == 'C':
        score += 1
        break

    elif answer == 'D':
        break

    else:
        print("Come on dude... you have only 4 options")


if score == 5:
    print("You scored 5 points, great job!!!")

elif score == 0:
    print("Unfortunately but you couldn't answer an any question")

else:
    print(f"You scored {score} points")
