# 추가 작성 필요 


# visited를 보고 1이면 A_list에 추가, 0이면 B_list에 추가
def get_snergy():



# 종료조건 : 절반의 재료를 선택했을 때 종료, 시너지 계산
# branch : 모든 재료 (N)
def recur(cnt):
    if cnt == N//2:
        # TODO : 시너지 계산
        a_total, b_total = get_snergy()
        return 
    
    for food_number in range(N):
        if visited[food_number]:
            continue

        visited[food_number] = 1
        recur(cnt + 1)
        # 선택 정보 초기화
        visited[food_number] = 0

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # 0이면 B음식, 1이면 A음식에 투입 
    visited = [0] * N 
    min_answer = 21e8
    recur()