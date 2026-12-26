T = 10

# 0 오른쪽 / 1 아래 / 2 왼쪽 / 3 위
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

for tc in range(1, T+1):
    N = int(input())
    lad_arr = [list(map(int, input().split())) for _ in range(100)]
    
    r = c = 0
    dir = 1
    
    while True:
        
        nr = r + dr[dir]
        nc = c + dc[dir]
        
        dir_in_list = []
        for dir_in in range(4):
            nr_in = r + dr[dir_in]
            nc_in = c + dc[dir_in]
        
        
    
    print(lad_arr)
    
    
    # print(f"{tc} {answer}")