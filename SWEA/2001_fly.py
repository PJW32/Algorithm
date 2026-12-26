T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]
    
    max_sum = 0
    
    for x in range(N-M+1):
        for y in range(N-M+1):
            
            # 기준점(r, c)이 잡혔음
            s = 0
            for r_in in range(x, x+M):
                for c_in in range(y, y+M):
                    s += arr[r_in][c_in]
            
            if max_sum < s:
                max_sum = s
            
print(f'#{tc} {max_sum}')