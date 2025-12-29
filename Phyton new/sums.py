limit = int(input('Whats the limit?'))
number = 0
calc = ''
add = 1
while  number < limit:
    number += add
    if calc != "":
        calc += " + "
 
    calc += str(add)
    add += 1
print(calc)
print(number)