x = int(input("enter the number "))
tup = (1,4,9,16,25,36,49,64,81,100)
idx = 0
while idx < len(tup):
    if(tup[idx] == x):
        print("found at ", idx)
idx += 1