Functions 

Think of a function like a blender.

You put things into the blender → it does some work → you get something out.

We will use this blender example to explain EVERYTHING.

🔹 1. Parameter (Argument)

Parameters are the items you put into the blender.

Example:
Fruit, milk, ice — these are the inputs.

In coding, parameters are the values you give to the function.

🔹 2. Function

A function is the blender itself — a machine that does a job.

It takes input (like fruit), does something (blends), and gives output (smoothie).

🔹 3. Return Value

The return value is the smoothie the blender gives back to you.

The function finishes its job and returns something.

🔹 4. Refactoring Code

Refactoring is like cleaning and organizing your kitchen.

You don't change what the blender makes —
you just arrange things so they look nicer and are easier to use.

Same in code: you clean it up without changing what it does.

🧠 How This Looks in Code (Still using the blender idea)
def make_smoothie(fruit, liquid):
    drink = fruit + " smoothie with " + liquid
    return drink


fruit and liquid → parameters (ingredients you put in)

make_smoothie → the function (the blender)

drink → return value (the smoothie)

Cleaning this code later → refactoring