from collections import deque

def in_range(r,c):
    if 0 <= r < N and 0 <= c < M:
        return True
    else:
        return False

def east_dir(nr,nc):
    if arr[nr][nc] in (1, 3, 6, 7):
        visited[nr][nc] = 1
        q.append((nr,nc))

def south_dir(nr,nc):
    if arr[nr][nc] in (1, 2, 4, 7):
        visited[nr][nc] = 1
        q.append((nr,nc))

def west_dir(nr,nc):
    if arr[nr][nc] in (1, 3, 4, 5):
        visited[nr][nc] = 1
        q.append((nr,nc))

def north_dir(nr,nc):
    if arr[nr][nc] in (1, 2, 5, 6):
        visited[nr][nc] = 1
        q.append((nr,nc))

# (0:동 1:남 2:서 3:북) 방향
dr, dc = [0, 1, 0, -1], [1, 0, -1, 0]
dir = ['e', 's', 'w', 'n']

T = int(input())

for tc in range(1, T+1):
    N, M, R, C, L = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # 필요 변수 생성
    q = deque()
    visited = [[0]*M for _ in range(N)]
    ans = 0

    # 처음 맨홀 위치 append 하기
    q.append((R, C))
    visited[R][C] = 1

    # 탈출에 소요된 시간(L)만큼 반복하기
    for _ in range(L-1):

        # 만약 반복하는 q가 비었다면 멈추기
        if not q:
            break

        # 한 번 반복할 때, 들어있는 만큼만 하기 
        for _ in range(len(q)):
            r, c = q.popleft()

            # 동남서북 탐색
            for dir in range(4):
                nr = r + dr[dir]
                nc = c + dc[dir]

                if not in_range(nr, nc):
                    continue
                # 뽑아서 반복할 대상 방문체크
                if visited[nr][nc] == 1:
                    continue

                # bfs를 시작할 대상의 종류 선택하기 
                # 범위 안에 있는지 필수 검사
                # 1. 1이면 동남서북 탐색
                if arr[r][c] == 1:
                    if dir == 0:
                        east_dir(nr,nc)
                    if dir == 1:
                        south_dir(nr,nc)
                    if dir == 2:
                        west_dir(nr,nc)
                    if dir == 3:
                        north_dir(nr,nc)

                # 2. 2이면 남북 탐색
                if arr[r][c] == 2:
                    if dir == 1:
                        south_dir(nr,nc)
                    if dir == 3:
                        north_dir(nr,nc)

                # 3. 3이면 동서 탐색
                if arr[r][c] == 3:
                    if dir == 0:
                        east_dir(nr,nc)
                    if dir == 2:
                        west_dir(nr,nc)
    
                # 4. 4이면 동북 탐색
                if arr[r][c] == 4:
                    if dir == 0:
                        east_dir(nr,nc)
                    if dir == 3:
                        north_dir(nr,nc)

                # 5. 5이면 동남 탐색
                if arr[r][c] == 5:
                    if dir == 0:
                        east_dir(nr,nc)
                    if dir == 1:
                        south_dir(nr,nc)

                # 6. 6이면 남서 탐색
                if arr[r][c] == 6:
                    if dir == 1:
                        south_dir(nr,nc)
                    if dir == 2:
                        west_dir(nr,nc)

                # 7. 7이면 서북 탐색
                if arr[r][c] == 7:
                    if dir == 2:
                        west_dir(nr,nc)
                    if dir == 3:
                        north_dir(nr,nc)

    for ar in range(N):
        for ac in range(M):
            if visited[ar][ac] == 1:
                ans += 1
                

    print(f'#{tc} {ans}')