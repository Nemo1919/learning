word = str(input('Please type in a word: '))
character = str(input('Please type in a character: '))
location = word.find(character)
while  (len(word) - location) >= 3:
   print(word[location: location +3])
   word = word[location:]
   if len(word) <= 2:
      break
if  location== -1 : print('NO way brah')
