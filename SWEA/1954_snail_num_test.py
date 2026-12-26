T = int(input())

dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

for tc in range(1, T+1):
    N = int(input())     # N x N 배열을 생성하는 변수
    snail_num = [[0]*N for _ in range(N)]
    
    r = 0
    c = 0
    dir = 0 
    
    for num in range(1, N*N+1):
        snail_num[r][c] = num      # 숫자를 입력
        
        nr = r + dr[dir]
        nc = c + dc[dir]
        
        if nr < 0 or nr >= N or nc < 0 or nc >= N or snail_num[nr][nc] != 0:
            dir = (dir + 1) % 4
            
        r += dr[dir]
        c += dc[dir]
        
    print(f'#{tc}')
    for i in range(N):
        print(*snail_num[i])