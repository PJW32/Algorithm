T = int(input())
for tc in range(1, T+1):
    
    N = int(input())
    arr = [[0]*N for _ in range(N)]
    count = 1
    
    nr = 0
    nc = 0
    arr[nr][nc] = 1

    dr = 0
    dc = 1
    
    while count != N**2:
        for leng in range(1, N+1):
        
            nr = nr +dr*leng
            nc = nc + dc*leng
                    
            if 0 > nr or nr >= N or 0 > nc or nc >= N or arr[nr][nc] != 0:
                if dr == 0 and dc == 1:
                    dr = 1
                    dc = 0
                elif dr == 1 and dc == 0:
                    dr = 0
                    dc = -1
                elif dr == 0 and dc == -1:
                    dr = -1
                    dc = 0
                elif dr == -1 and dc == 0:
                    dr = 0
                    dc = 1
                break
                    
        count += 1
        arr[nr][nc] = count
        
    print(arr)                

# 방향 전환을 언제 하냐
# 1. 범위를 초과하거나 or 2. 적혀있는 숫자가 있거나
# r, c > nr = r+dr[dir], nc = c+dc[dir] 
# 0 > nr or nr >= N or 0 > nc or nc >= N
# arr[nr][nc] != 0