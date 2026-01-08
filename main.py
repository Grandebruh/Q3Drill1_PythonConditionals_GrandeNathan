from pyscript import document, display

def adding_numbers(e):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    result = (num1 + num2) / 2

    #Displays if you passed or not
    if result >= 75 :
        message = f"Your average is: {result}"
        passing = "You passed :D"

    else :
        message = f"Your average is: {result}"
        passing = "You FAILEDDDD!!!!!"

    display(message, target = 'output1')
    display(passing, target = 'output2')
