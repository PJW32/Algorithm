def choose(cnt, start):
    global answer

    if cnt == M:
        answer = min(answer, dist_cal(pick_list))
        return

    for i in range(start, len(c_points)):
        pick_list.append(c_points[i])
        choose(cnt + 1, i + 1)
        pick_list.pop()

def dist_cal(pick_list):
    total_dist = 0
    
    for hr, hc in h_points:
        min_dist = float('inf')
        
        for cr, cc in pick_list:
            dist = abs(cr-hr) + abs(cc-hc)
            min_dist = min(dist, min_dist)
        
        total_dist += min_dist
    
    return total_dist

N, M = map(int, input().split())

arr = [list(map(int, input().split())) for _ in range(N)]

# 치킨집/집 위치
c_points = []
h_points = []

# comb계산에 쓰는 빈 리스트
pick_list = []

# 치킨집 리스트
for r in range(N):
    for c in range(N):
        if arr[r][c] == 2:
            c_points.append((r,c))
            arr[r][c] = 0
        if arr[r][c] == 1:
            h_points.append((r,c))

answer = float('inf')

choose(0, 0)

print(answer)