# Author: Niklas Christensen
# Date: 2025-10-07



print('Ei24 - genrep praktiskt prov ht25')

while True:
    resistorer=input('Ange Resistorer:' )
    if resistorer == '0' or resistorer == ' ':
        print('Serieresistans: ',0)
        print('Parallellresistans',0)
        break
    if resistorer == 'q':
        break
    parts = resistorer.split(' ')

    value=[]
    for p in parts:
        value.append(int(p))

    serie = 0
    para = 0

    for v in value:
        serie += v
        para += 1 / v

    paralell = 1 / para
    print('Serieresistans: ',serie)
    print('Parallellresistans',paralell)
    break



