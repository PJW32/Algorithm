
dr = [-1, 1, 0, 0]
dc = [0, 0, 1, -1]

# 공의 이동 함수
def move(r, c, d):
    moved = 0

    while True:
        nr = r + dr[d]
        nc = c + dc[d]

        if board[nr][nc] == '#':
            break

        r, c = nr, nc
        moved += 1

        if board[r][c] == 'O':
            break

    return r, c, moved

# dfs
def dfs(depth, rr, rc, br, bc):
    global success

    # 10번 안에 성공했으면 그냥 끝내
    # 재귀도 다 끝내
    if success:
        return

    # 10번 초과했으면 그냥 끝내
    if depth > 10:
        return

    state = (rr, rc, br, bc)

    # 방문했던 상태면 끝내 
    # 적은 횟수로 방문했던 상태인데, 횟수만 늘어났으면 소용X
    if state in visited:
        return

    # 시작 전에 방문 체크
    visited.add(state)

    # 4방 탐색
    for dir in range(4):
        nrr, nrc, red_move = move(rr, rc, dir)
        nbr, nbc, blue_move = move(br, bc, dir)

        # 파란색이 구멍으로 빠지면 더 볼 필요 없음
        if board[nbr][nbc] == 'O':
            continue

        # 빨간 공이 빠지면, 성공으로 간주
        # 10번 안에만 체크하면 되니까 모든 과정 종료 
        if board[nrr][nrc] == 'O':
            success = True
            return

        # 만약 두 공이 만났으면, 먼저 온 사람에게 자리 양보
        if nrr == nbr and nrc == nbc:
            if red_move > blue_move:
                nrr -= dr[dir]
                nrc -= dc[dir]
            else:
                nbr -= dr[dir]
                nbc -= dc[dir]

        # 다 처리했으면, 다시 기울이기
        dfs(depth + 1, nrr, nrc, nbr, nbc)

    visited.remove(state)


# 입력 저장
N, M = map(int, input().split())
board = [list(map(str, input().strip())) for _ in range(N)]

# 상수 생성
rr = rc = br = bc = 0
visited = set()
success = False

# 각 자리 값을 저장하고, 빈칸으로 만들기
for r in range(N):
    for c in range(M):
        if board[r][c] == 'R':
            rr, rc = r, c
            board[r][c] = '.'
        elif board[r][c] == 'B':
            br, bc = r, c
            board[r][c] = '.'

# dfs 실행 
dfs(1, rr, rc, br, bc)

if success:
    answer = 1
else:
    answer = 0

print(answer)