N, M = map(int, input().split())


def perm(count):
    
    if count == (M+1):
        return
    
    num_list = []
    
    for i in range(N):
        num_list.append(i)
        print(num_list)
        perm(count+1)
        num_list.pop()
        
        
perm(0)