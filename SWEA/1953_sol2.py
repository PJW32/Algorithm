from collections import deque

# 동서남북
dr = [0, 0, 1, -1]
dc = [1, -1, 0, 0]

def move_rule(dir, nr, nc):
    global cnt
    
    # 동쪽 규칙
    if dir == 0 and (board[nr][nc] == 1 or board[nr][nc] == 3 or board[nr][nc] ==6 or board[nr][nc] == 7):
            q.append((nr, nc))
            cnt += 1
            visited[nr][nc] = 1
            
    # 서쪽 규칙 
    elif dir == 1 and (board[nr][nc] == 1 or board[nr][nc] == 3 or board[nr][nc] == 4 or board[nr][nc] == 5):
            q.append((nr, nc))
            cnt += 1
            visited[nr][nc] = 1
            
    # 남쪽 규칙
    elif dir == 2 and (board[nr][nc] == 1 or board[nr][nc] == 2 or board[nr][nc] == 4 or board[nr][nc] == 7):
            q.append((nr, nc))
            cnt += 1
            visited[nr][nc] = 1
            
    # 북쪽 규칙 
    elif dir == 3 and (board[nr][nc] == 1 or board[nr][nc] == 2 or board[nr][nc] == 5 or board[nr][nc] == 6):
            q.append((nr, nc))
            cnt += 1
            visited[nr][nc] = 1

def move():
    global cnt, q

    for _ in range(L-1):

        if not q:
            break

        for _ in range(len(q)):
            cur_r, cur_c = q.popleft()

            if board[cur_r][cur_c] == 1:
                dirs = [0, 1, 2, 3]
            elif board[cur_r][cur_c] == 2:
                dirs = [2, 3]
            elif board[cur_r][cur_c] == 3:
                dirs = [0, 1]
            elif board[cur_r][cur_c] == 4:
                dirs = [0, 3]
            elif board[cur_r][cur_c] == 5:
                dirs = [0, 2]
            elif board[cur_r][cur_c] == 6:
                dirs = [1, 2]
            elif board[cur_r][cur_c] == 7:
                dirs = [1, 3]
            else:
                continue

            for dir in dirs:
                nr = cur_r + dr[dir]
                nc = cur_c + dc[dir]

                if nr < 0 or nr >= N or nc < 0 or nc >= M:
                    continue

                if visited[nr][nc]:
                    continue

                move_rule(dir, nr, nc)

    return cnt


T = int(input())

for tc in range(1, T+1):
    # 입력 저장 
    N, M, R, C, L = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]
    
    # 방문 체크 
    visited = [[0]*M for _ in range(N)]
    # 큐 생성
    q = deque()
    cnt = 1
    
    # 처음 자리 큐 넣기 
    q.append((R,C))
    visited[R][C] = 1
    
    answer = move()
    print(f'#{tc} {answer}')