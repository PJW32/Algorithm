def sum_fuel(row, col, prev_dir, value):
    global answer
    
    # 이미 answer보다 크면 반환하기 
    if answer <= value:
        return
    
    # 끝에 도달했으면 반환해라
    if row == N:
        answer = min(answer, value)
        return
    
    # 한 행에 모든 값 방문하기
    for d in directions:
        # 같은 방향이면 연속 이동 금지
        if d == prev_dir:
            continue
        next_col = col + d
        if 0 <= next_col < M:
            sum_fuel(row + 1, next_col, d, value + space_mat[row][next_col])

# -----------------------------------------

# 인풋 받기
N, M = map(int, input().split())
space_mat = [list(map(int, input().split())) for _ in range(N)]

answer = float('inf')
directions = [-1, 0, 1]

# 첫 번째 행(0행)의 모든 열에서 시작
for start_col in range(M):
    # 직전 방향은 -2처럼 directions에 없는 값으로 시작
    sum_fuel(1, start_col, -2, space_mat[0][start_col])

print(answer)