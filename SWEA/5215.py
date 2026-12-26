T = int(input())
for tc in range(1, T+1):
    N, cal_max = map(int, input().split())
    scores = []
    cals = []
    
    for i in range(N):
        score, cal = map(int, input().split())
        scores.append(score)
        cals.append(cal)
    
    
    print(f"#{tc} {answer}")
    
# ----------------

T = int(input())

for tc in range(1, T + 1):
    N, L = map(int, input().split())

    ingredients = []

    for _ in range(N):
        score, kcal = map(int, input().split())
        ingredients.append((score, kcal))

    answer = 0

    def dfs(idx, total_score, total_kcal):
        global answer

        # 칼로리 제한 초과
        if total_kcal > L:
            return

        # 모든 재료를 확인한 경우
        if idx == N:
            answer = max(answer, total_score)
            return

        score, kcal = ingredients[idx]

        # 1. 현재 재료 선택
        dfs(idx + 1, total_score + score, total_kcal + kcal)

        # 2. 현재 재료 선택하지 않음
        dfs(idx + 1, total_score, total_kcal)

    dfs(0, 0, 0)

    print(f"#{tc} {answer}")
    
    
# ------------
# 내 문제 풀이 dfs

T = int(input())

def dfs(count, total_score, total_cal):
    global answer
    
    if total_cal > L:
        return
    
    if count == N:
        answer = max(answer, total_score)
        return
    
    dfs(count+1, total_score+ingred_list[count][0], total_cal+ingred_list[count][1])
    
    dfs(count+1, total_score, total_cal)

for tc in range(1, T+1):
    # N: 재료의 개수, L: 칼로리 제한
    N, L = map(int, input().split())
    
    ingred_list = []
    answer = 0
    
    for _ in range(N):
        score, cal = map(int, input().split())
        ingred_list.append((score, cal))
    
    dfs(0, 0, 0)
    
    print(f"#{tc} {answer}")