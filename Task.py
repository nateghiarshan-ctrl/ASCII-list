def pASCII():
    x1 = int(input("Enter ASCII number 1 to make a word: "))
    x2 = int(input("Enter ASCII number 2 to make a word: "))
    x3 = int(input("Enter ASCII number 3 to make a word: "))
    x4 = int(input("Enter ASCII number 4 to make a word: "))
    x5 = int(input("Enter ASCII number 5 to make a word: "))
    x6 = int(input("Enter ASCII number 5 to make a word: "))
    return [x1,x2,x3,x4,x5,x6]


#Main program
ASCII_list = pASCII()
for i in ASCII_list:
   print(chr(i))
   

"""
97
114
115
104
97
110
"""