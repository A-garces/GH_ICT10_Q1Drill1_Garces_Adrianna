# Working with Numbers
from pyscript import display, document

def adding_numbers(e):  
    first_input = float(document.getElementById('a').value)
    second_input = float(document.getElementById('b').value)
    height = float(document.getElementById('h').value)
    area = 0.5 * (first_input + second_input) * height
    result = f"The area of a Trapezoid is {area}"
    
    document.getElementById('output').innerHTML = {result}