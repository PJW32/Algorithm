from collections import deque

dr = [1, -1, 0, 0]
dc = [0, 0, 1, -1]

def dfs(r, c):
    visited[r][c] = 1
    cnt = 1
    
    for dir in range(4):
        nr = r + dr[dir]
        nc = c + dc[dir]
        
        if nr < 0 or nr >= N or nc < 0 or nc >= N:
            continue
        
        if visited[nr][nc] == 1:
            continue
        
        if arr[nr][nc] == 1:
            cnt += dfs(nr, nc)
            
    return cnt

def bfs(r, c):
    q = deque()
    cnt = 1
    
    visited[r][c] = 1
    q.append((r, c))
    
    while q:
        r, c = q.popleft()
        for dir in range(4):
            nr = r + dr[dir]
            nc = c + dc[dir]
            
            if nr < 0 or nr >= N or nc < 0 or nc >= N:
                continue
            
            if visited[nr][nc] == 1:
                continue
            
            if arr[nr][nc] == 1:
                cnt += bfs(nr, nc)
    
    return cnt
            


N = int(input())
arr = [list(map(int, input())) for _ in range(N)]

visited = [[0]*N for _ in range(N)]
apt_list = []

for i in range(N):
    for j in range(N):
        if arr[i][j] == 1 and visited[i][j] == 0:
            # dfs이용
            # apt_list.append(dfs(i, j))
            # bfs이용
            apt_list.append(bfs(i, j))

apt_list.sort()

print(len(apt_list))
for x in apt_list:
    print(x)