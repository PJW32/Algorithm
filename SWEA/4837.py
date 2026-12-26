def powerset(start, nums, total):
    global count
    
    if total > K:
        return
    
    if nums == N:
        if total == K:
            count += 1
        return
    
    for i in range(start, 13):
        
        powerset(i+1, nums+1, total+i)


T = int(input())

for tc in range(1, T+1):
    N, K = map(int, input().split())
    count = 0
    
    powerset(1,0,0)
    
    print(f'#{tc} {count}')