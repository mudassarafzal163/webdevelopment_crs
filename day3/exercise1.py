#Computer picks a random number 1 to 50
# user keep guessing until correct
#Say too high or too low each time
# At the end show how many attempts it took ......give up after 7 attempts
import random
secret= random.randint(1,50)
guess_count=7
attempts=0
while guess_count >0:
    user_guess=int(input("Enter your guess number: "))

    attempts= attempts +1
    guess_count = guess_count-1
    if user_guess == secret:
          print("Correct ")
          break
    elif user_guess > secret:
            print(" too High")
    else:            
            print("too low ")
print("Total attempts:", attempts)


    

