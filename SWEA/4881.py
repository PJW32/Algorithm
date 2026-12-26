def dfs(cnt, N):
    global answer, result
    
    # 가지치기
    if answer >= result:
        return
    
    # 최대 도달 시 종료
    if cnt == (N):
        result = min(result, answer)
        return
    
    for i in range(N):
        
        if visited[i] == 1:
            continue
        
        # 정답 더하기
        answer += arr[cnt][i]
        # 방문 체크
        visited[i] = 1
        
        dfs(cnt+1, N)
        
        # 원복
        answer -= arr[cnt][i]
        visited[i] = 0

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    answer = 0
    result = float('inf')
    
    # 행 방문 체크
    visited = [0]*N
    
    dfs(0, N)
    
    print(f'#{tc} {result}')
    
# -----------------------
# 틀린 답 입니다
def dfs(cnt):
    global answer
    if visited[]
    
    
    if cnt == 0:
        new_answer = answer + arr[cnt-1][i]
        answer = min(answer, new_answer)
        return
    
    for i in range(N):
        if visited[i] == 1:
            continue
        
        val += arr[cnt-1][i]
        
        visited[i] = 1
        
        dfs(cnt-1)
        
        visited[i] = 0
        return 
    
    return


T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = []
    visited = [0 for _ in range(N)]
    answer = float('inf')
    
    for _ in range(N):
        nums = list(map(int, input().split()))
        arr.append(nums)
    
    print(arr)
    
    dfs(N)
    
    print(f"#{tc} {answer}")
    
# -------------
T = int(input())

for tc in range(1, T + 1):
    N = int(input())

    arr = []
    for _ in range(N):
        arr.append(list(map(int, input().split())))

    visited = [0] * N
    answer = float('inf')

    def dfs(row, total):
        global answer

        if total >= answer:
            return

        if row == N:
            answer = min(answer, total)
            return

        for i in range(N):
            if visited[i] == 1:
                continue

            visited[i] = 1

            dfs(row + 1, total + arr[row][i])

            visited[i] = 0

    dfs(0, 0)

    print(f"#{tc} {answer}")