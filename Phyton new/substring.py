word = input('Word: ')
limit = -1
lenght = len(word) * -1
while limit >= lenght:
    print(word[limit +1: -1])
    limit -= 1

print(word[0:-1])