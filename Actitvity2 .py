def OnTime(n):
    iteration=0
    for i in range(n):
        iteration+=1
    print("When n is",n," the number of iterations is:",iteration)

    OnTime(10)
    OnTime(20)
    OnTime(42)

print("\nWith increase in 'n' the time taken by our code also increases")