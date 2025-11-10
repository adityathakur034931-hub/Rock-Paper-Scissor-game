import random
"1 rock"
"-1 paper"
"0 scissor"

computer = random.choice([1,-1,0])
youstr = input("enter your choice:")
youdict = {"r": 1 , "p": -1 , "s": 0}
reversedict ={1: "rock" , -1: "paper" , 0: "scissor"}

you =youdict[youstr]
print(f"You Chose {reversedict[you]}\nComputer Chose {reversedict[computer]}")

if(you == computer):
    print("it's draw")
else:
    if(computer==-1 and you==1):
        print("you lose")
    elif(computer==-1 and you==0):
        print("you win")
    elif(computer==1 and you==-1):
        print("you win")
    elif(computer==1 and you==0):
        print("you lose")
    elif(computer==0 and you==-1):
        print("you lose")
    elif(computer==0 and you==1):
        print("you win")
    else:
        print("something went wrong")

