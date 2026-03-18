inf = int(input("Limite Inferior: "))
sup = int(input("Limite Superior: "))

for num in range(inf, sup + 1):
    if num > 1:
        e_primo = True
        for i in range(2, num):
            if num % i == 0:
                e_primo = False
                break 
        
        if e_primo:
            print(num)