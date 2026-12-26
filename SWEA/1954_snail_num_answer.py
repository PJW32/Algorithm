T = int(input())

# 델타 전역 변수 정의
# 오른쪽 0 / 아래 1 / 왼쪽 2 / 위 3
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

for tc in range(1, T+1):
    
    N = int(input())
    snail_num = [ [0] * N for _ in range(N) ]
    
    counts = [N]
    
    for i in range(N-1, 0, -1):
        counts.append(i)
        counts.append(i)
        
    r = c = 0
    dir = 0 
    number = 1
    # count : 현재 장향으로 찍어줄 횟수
    for count in counts:
        
        # count 만큼 이동하면서 숫자 찍기 
        for _ in range(count):
            # 1. 숫자 찍기
            snail_num[r][c] = number
            number += 1
            
            # 2. 이동
            r += dr[dir]
            c += dc[dir]
            
        r -= dr[dir]
        c -= dc[dir]
        dir = (dir+1) % 4
        r += dr[dir]
        c += dc[dir]
        
    print(f"#{tc}")
    for i in range(N):
        print(*snail_num[i])