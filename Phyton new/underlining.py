# wqord = input('Type in a string:')

# while word != '' :
#     print(word)
#     print('-' * len(word))
#     word = input('Type in a string:')


string = input("Please type in a string: ")

length = len(string)
i = length - 1    # start from the position just before the last character

while i >= 0:
    print(string[i:])    # print from current position to the end
    i -= 1               # move one step towards the beginning