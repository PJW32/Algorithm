
T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for tc in range(1, T + 1):
    K, N, M = map(int, input().split())
    charge_num = list(map(int, input().split()))
    
    stations = [0]*(N+1)
    for x in charge_num:
        stations[x] = 1
    stations[N] = 1
    
    current_idx = 0
    count_charge = 0

    while current_idx < N:
        count_charge += 1
        
        for i in range(0, K+1):
            if stations[current_idx + K - i] == 1:
                current_idx += (K - i)
                break
            elif i == K:
                print(0)
                break
                
    print(f"#{tc} {count_charge}")
    
# /////////////////////////////////////////////////////////////////////    
# 2

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for tc in range(1, T + 1):
    K, N, M = map(int, input().split())
    charge_num = list(map(int, input().split()))
    
    stations = [0]*(N+1)
    for x in charge_num:
        stations[x] = 1
    stations[N] = 1
    
    current_idx = 0
    count_charge = 0

    while current_idx + K < N:
        found = False
        for next_pos in range(current_idx + K, current_idx, -1):
            if stations[next_pos] == 1:
                current_idx = next_pos
                count_charge += 1
                found = True
                break
        if not found:
            count_charge = 0
            break
                
    print(f"#{tc} {count_charge}")