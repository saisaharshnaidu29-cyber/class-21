def palind(r):
    e = len(r)-1
    s = 0
    while(s<e):
        if(r[s] !=r [e]):
            return False
        s+=1
        e-=1
    return True

r =  (1, 3, 4, 6, 7, 4, )
if(palind(r)):
    print("the turple in flip-flop")
else:
    print("the turple is not flip-flop")
