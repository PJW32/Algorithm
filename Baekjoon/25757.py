N, G = input().split()
N = int(N)

person_set = {str(input()) for _ in range(N)}
person_num = len(person_set)

if G == 'Y':
    answer = person_num//1
elif G == 'F':
    answer = person_num//2
elif G == 'O':
    answer = person_num//3
    
print(answer)