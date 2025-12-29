
gryffindor = 0
rawenclaw = 0
Huffelpuff = 0
slytherin = 0
print(' Do you like Dawn or Dusk?')
print(' 1) Dawn')
print(' 2) Dusk')

answer = int(input("CHoose 1 or 2"))
if answer == 1:
  gryffindor += 1
  rawenclaw += 1
elif answer == 2:
  Huffelpuff += 1
  slytherin += 1
else:
  print("Wrong input.")

print('When am dead I want people to remember me as:')
print(' 1) The Good')
print(' 2) The Great')
print(' 3) The Wise')
print(' 4) The Bold') 
answer = int(input("Choose 1, 2, 3 or 4"))
if answer == 1:
  Huffelpuff += 2
elif answer == 2:
  slytherin += 2
elif answer == 3:
  rawenclaw += 2
elif answer == 4:
  gryffindor += 2
else:
  print("Wrong input.")

print('Which kind of instrument most pleases your ear?')
print(' 1) The violin')
print(' 2) The trumpet')
print(' 3) The piano')
print(' 4) The drum')
answer = int(input("Choose 1, 2, 3 or 4"))
if answer == 1:
    slytherin += 4
elif answer == 2:
    Huffelpuff += 4
elif answer == 3:
    rawenclaw += 4
elif answer == 4:
    gryffindor += 4
else:
    print("Wrong input.")

print('Final Scores:' , 'gryffindor:', gryffindor, 'rawenclaw:', rawenclaw, 'Huffelpuff:', Huffelpuff, 'slytherin:', slytherin) 