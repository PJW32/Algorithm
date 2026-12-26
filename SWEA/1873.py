# 맵 밖 이동 제한
# T : 테스트케이스
# H : 높이, W : 너비 

# 이동(UDLR)
# 1. 현재 탱크의 위치 > tank_r, tank_c
# 2. 이동 시킬 수 있는 곳인지 검사
#     ㄱ. 이동 가능 : 탱크 이동 + 고개 돌리기
#     ㄴ. 이동 불가능 : 고개 돌리기

# 포탄 발사 
# 1. 현재 탱크의 위치/방향 파악 > 딕셔너리로 하자
# 2. 포탄 이동(아래조건 만족할 때까지 -> while을 사용할거기 때문)
#    ㄱ. 맵 안쪽에 있을 때
#    ㄴ. 벽이 아닐 때 


# 이동 방향(델타: Up, Down, Right, Left)
order_dict = {
    'U' : (-1,0,'^'),
    'D' : (1,0,'v'),
    'R' : (0,1,'>'),
    'L' : (0,-1,'<')
}

# 쳐다보는 방향
direc_dict = {
    '^': (-1, 0),
    'v': (1, 0),
    '<': (0, -1),
    '>': (0, 1),
}

# 임무 수행
def go(order):
    global tank_r
    global tank_c
    
    # 이동 확인
    # 변화값 대입
    if order == 'U' or order == 'D' or order == 'L' or order == 'R':
        dr, dc, direct = order_dict[order]
        
        # 이동 가능한지 먼저 체크
        nr = tank_r + dr
        nc = tank_c + dc
        
        # 이동 가능하다면 이동하고, 방향까지
        if 0 <= nr < H and 0 <= nc < W and board[nr][nc] == '.':
            board[tank_r][tank_c] = '.'
            board[nr][nc] = direct
            tank_r, tank_c = nr, nc
        
        # 이동이 불가능하다면
        else:
            board[tank_r][tank_c] = direct
    
    # 슈팅
    else:
        dr, dc = direc_dict[board[tank_r][tank_c]]
        
        nr = tank_r + dr
        nc = tank_c + dc
        
        # 맵 안쪽일 때
        while 0 <= nr < H and 0 <= nc < W:
            
            # 흙 벽 만남
            if board[nr][nc] == '*':
                board[nr][nc] = '.'
                break
            
            # 철 벽 만남
            if board[nr][nc] == '#':
                break
            
            # 벽을 만나지 않음
            nr += dr
            nc += dc



T = int(input())

for tc in range(1, T+1):
    H, W = map(int, input().split())
    board = [list(input().strip()) for _ in range(H)]
    
    # 탱크 초기 위치 찾기
    tank_r, tank_c = -1, -1
    
    for r in range(H):
        for c in range(W):
            if board[r][c] == '^' or board[r][c] == '>' or board[r][c] == '<' or board[r][c] == 'v':
                tank_r = r
                tank_c = c
            if tank_r != -1:
                break
    
    # 동작 수행 과정 수행
    N = int(input())
    seqs = input().strip()

    # 한 개씩 수행하기
    for seq in seqs:
        go(seq)

    print(f"#{tc}", end=' ')
    for r in range(H):
        for c in range(W):
            print(board[r][c], end='')
        print()