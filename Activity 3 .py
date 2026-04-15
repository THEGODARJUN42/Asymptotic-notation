def Onsquaretime(n):
    iteration=0
    for i in range(n):
        for j in range(n):
            print("*",end=" ")
            iteration+=1
        print("")
    print("When n is",n," the number of iterations is:",iteration)

Onsquaretime(5)
Onsquaretime(4)
Onsquaretime(3)

print("\nWith increase in 'n' the time taken by our code Takes equal time" )
print("O(n^2)")