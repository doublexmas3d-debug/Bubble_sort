#bubble sort algorithm
import random
list = [random.randint(1, 100) for i in range(1000)]
for _ in range(len(list) - 1) :
    sorted_check = True
    for i in range(len(list) - 1) :
        if list[i+1]<list[i]:
            temp = list[i]
            list[i] = list[i+1]
            list[i+1] = temp 
            temp = 0   
            sorted_check = False
            
        #Checking for sorted
        if sorted_check:
            print("sorted ! ")
            print(list)
            break
