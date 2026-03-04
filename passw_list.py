#password list check

password="spring"

with open("seasons.txt","r") as file:
    for line in file:
        guess=line.strip()
       
        if guess==password:
            print("Password found:",guess)
            break
        else:
            print("Trying password:",guess)