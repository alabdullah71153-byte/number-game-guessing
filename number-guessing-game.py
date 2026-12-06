import random 
secret= random.randint(0, 20)
tries =0
guess =0
print("i'm thinking of number between 0 and 20")
while guess != secret:
   
 text =input("Take a guess: ")
 if not text.isdigit():
    print("please enter a vaild number>") 
    continue
 guess =int(text)
 tries += 1
 if guess < secret:
    print("Too low! Try again")
 elif guess > secret:
    print("Too high! Try again")
 else:
  print(f"nice! You got it in {tries} tries.")
