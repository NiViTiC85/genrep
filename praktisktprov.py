# Author: Niklas Christensen
# Date: 2025-10-10

multi = input("Vilka tabeller vill du beräkna? ")
tab_list = multi.split()

tab_int=[]
for t in tab_list:
    tab_int.append(int(t))

for t in tab_int:
    print()
    
    for r in range(1, 11):
        sol = r*t
        print(f"{r} * {t} =",sol)
       
