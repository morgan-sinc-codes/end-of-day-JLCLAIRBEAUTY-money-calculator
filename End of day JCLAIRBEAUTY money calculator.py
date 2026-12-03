# This program alows myself as a lash tech to type in how many infils and full sets i have done in a day and get back the exact
# amount of money i made.

import os
os.system("cls")

full_set = {
 "A" : 75,
 "B" : 85,
 "C" : 90
}

print("Hi Morgan, welcome to your money end of day calculator where I calculate the amount of money you make everyday")
infills = input("Let us start with infills, Did you carry out any infills today? Please answer yes or no ").lower()
if infills == "yes":
    num_infills = int(input("How many infills did you carry out today "))
    money_infills = num_infills*55 
    print(f"The money you made from infill appointments today is £{money_infills:.2f}")
else:
    print("Okay no infills")
    money_infills = 0

fullset_done = input("Now lets move onto fullsets, did you carry out any full sets today? Please answer yes or no ").lower()
if fullset_done == "yes":
   print("To minimise the program and make life easier, we have grouped full sets by prices and they are as follows:")
   print(" A = represents Classics, hybrids and russian volumes, B = represents all the wispy sets and C = represenets the thick russian volume")
   for style in full_set:
        print(f"{style.title()}: £{full_set[style]}")
   num_a = int(input("How many As did you do today "))
   num_b = int(input("How many Bs did you do today "))
   num_c = int(input("How many C did you do today "))
   money_fullset = (num_a*full_set["A"]) + (num_b*full_set["B"]) + (num_c*full_set["C"])
   print (f"The total amount of money you made from full sets today is: £{money_fullset:.2f}")
       
else:
    print("Okay thats no full sets today then")
    money_fullset= 0 

print(f"The total amount of money you made today is: £{money_fullset + money_infills:.2f}")
    

