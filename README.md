# End of Day JLCLAIRBEAUTY Money Calculator

This program is created for myself, so that at the end of the day when I finish work, I can type in how many infills or full sets I did, and it outputs the total amount of money I made that day.

## Why I built it
I built this program to do the quick calculations for me, without having to actually work out the numbers myself.

## What it does
- It asks if I did any infills today
- If no, the program moves straight on to asking if I did any full sets today
- If yes, the program asks how many, then shows the amount of money made today from infills only
- The program then moves on to full sets and asks if I did any full sets
- If no, the program calculates how much was made for the whole day and gives me that amount
- If yes:
  - The program explains that the full sets have been grouped, and which sets are in which group
  - The program then asks how many sets I did from each group
  - Finally, the program adds the infill and full set money together and outputs the total amount of money made today

## Why I grouped full sets by price
I grouped the full sets by price to make the code cleaner, less complicated, and easier to read and work with. I thought having to write out the full name of each set I offer would be quite tedious, so I grouped them into sections by price. The basic full sets are all £75, so they became group A. The wispy sets are £85, so they are group B. Finally, group C is my last set, which is £90, so it is its own group. Now all I have to do is type how many As, Bs and Cs I did, instead of running through every single one of my sets and saying how many of each I did. Doing this cut the code down and made it shorter.

## What I learned
- Using **`int(input())`** to turn what the user types into a real number, because `input()` always gives back text, and you can't do maths with text
- Curly brackets **`{ }`** only go **inside f-strings**. Using them in normal maths made my program crash
- **`print`** only shows something on the screen, it doesn't store it. I wrote `money_fullset = print(...)` and it wiped my full set money completely, even though the right amount showed on screen
- The line an error points to **isn't always the line that caused it**. My total line kept erroring, but the real mistake was a few lines higher up
- Making sure **every route** (yes and no) sets the variables my final total needs, e.g. setting `money_infills = 0` when there were no infills, so the total doesn't crash
- **Indentation** decides what belongs to what. One line with the wrong spacing reset my full set money to £0 every time
- Python is **case-sensitive**: `full_set` and `Full_set` are two different names, and so are `"c"` and `"C"` in a dictionary
- Giving each variable its **own clear name**, e.g. keeping `num_infills` (how many) separate from `money_infills` (how much money)

## How to run it
You need Python 3 installed. In the terminal, run:

    python "End of day JLCLAIRBEAUTY money calculator.py"

## Ideas for next time
- Include any add-on appointments
- Work out how many more infills or full sets I would need to do to reach a set goal amount
- Include a daily money goal, and show how far I was from it, or a congratulations message if I hit it
