N = int(input())

if (N-1)%4 == 0 or (N-3)%4 == 0:
    print('SK')
elif (N-1)%2 == 0 or (N-3)%2 == 0:
    print('SK')
else:
    print('CY')