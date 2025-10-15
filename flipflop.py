def flipflop(r):
    E = len(r)-1
    S = 0
    while S < E:
        if (r[S]) != (r[E]):
            return False
        S += 1
        E -= 1
    return True
r = (1,2,3,3,2,1)
if (flipflop(r)):
    print("The tuple is a palindrome")
else:
    print("This tuple isnt a palindrome")