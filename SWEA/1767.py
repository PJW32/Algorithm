# 세히님 코드

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

# idx : 지금 고려 중인 코어의 인덱스
# core_count : 연결된 코어 수
def dfs(idx, core_cnt, wire_len):
    global max_core, min_len

    # 가지치기
    if core_cnt + (len(cores) - idx) < max_core:
        return

    # 종료
    if idx == len(cores):
        if core_cnt > max_core:
            max_core = core_cnt
            min_len = wire_len
        elif core_cnt == max_core:
            min_len = min(min_len, wire_len)
        return

    r, c = cores[idx]

    for dir in range(4):
        nr, nc = r, c
        length = 0

        # 연결 가능한지 확인
        while True:
            nr += dr[dir]
            nc += dc[dir]

            if nr < 0 or nr >= N or nc < 0 or nc >= N:
                break
            
            if cell[nr][nc] != 0:
                length = 0
                break

            length += 1

        if length == 0:
            continue

        # 전선 설치
        nr, nc = r, c
        for _ in range(length):
            nr += dr[dir]
            nc += dc[dir]
            cell[nr][nc] = 2
        
        dfs(idx + 1, core_cnt + 1, wire_len + length)

        # 전선 제거
        nr, nc = r, c
        for _ in range(length):
            nr += dr[dir]
            nc += dc[dir]
            cell[nr][nc] = 0

    # 연결 안한 케이스도 봐야되기 때문
    dfs(idx + 1, core_cnt, wire_len)


T = int(input())

for tc in range(1, T+1):
    N = int(input())
    cell = [list(map(int, input().split())) for _ in range(N)]

    cores = []

    for i in range(N):
        for j in range(N):
            if cell[i][j] == 1:
                if i == 0 or i == N-1 or j == 0 or j == N-1:
                    continue
                cores.append((i, j))

    max_core = 0
    min_len = N**2

    dfs(0, 0, 0)

    print(f'#{tc} {min_len}')