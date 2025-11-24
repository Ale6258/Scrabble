for a in range(1, 10**3):
    for b in range(1, 10**3):
        if a**b**2 == b**a:
            print(a, b)

        if a == 10: 
            print("OK")

        if a == 100: 
            print("OK")

        if a == 200: 
            print("OK")