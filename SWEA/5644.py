# 입력을 받을 때 (c,r)로 받아도 무관하다

# 필요한 변수들
## dr, dc -> 방향 전환
## T -> tc 수
## M -> 이동 횟수
## N -> 배터리의 수
## A,B -> 각각 A/B의 이동 경로(델타의 인덱스)
## human_rcs -> A(0)와 B(1)의 좌표 표현
## BC_info -> 배터리의 정보 (N개-4개(좌표, 범위, 충전량))
## charge_idxs -> 각 사용자가 충전하는 위치를 모아논 리스트 (2차원리스트)
##                  (0) A가 충전할 수 있는 위치 인덱스
##                  (1) B가 충전할 수 있는 위치 인덱스

# 수행 과정
# 1. 이동 -> M번 (반복문)
#   2. 이동한 위치에서 A/B가 충전할 수 있는 충전소 파악
#       2-1. A,B ~ 충전소 간의 거리를 파악 
#           -> 해당 거리가 충전 범위 이내이면 충전 가능
#   3. 최적의 충전량 고르기 -> max값
#       3-1. A만 충전할 수 없는 경우
#       3-2. B만 충전할 수 없는 경우
#       3-3. A와 B 둘 다 충전이 가능한 경우
#       3-4. A B 둘다 충전이 불가능한 경우는 1 2 번에서 걸리기 때문에 필요없음
#   4. max 값 누적

# ---------------------(풀이 시작)-----------------------------------------

# 1:상, 2:우, 3:하, 4:좌
# 좌표가 원래 좌표와 다르니 유의하기
dr = [0, 0, 1, 0, -1]
dc = [0, -1, 0, 1, 0]

T = int(input())

for tc in range(1, T+1):
    answer = 0
    
    # M:이동 횟수,  N:배터리의 수
    M, N = map(int, input().split())
    
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    
    # 좌표를 바꿔야 하니까 리스트로 저장하기
    human_rcs = [[1,1], [10,10]]
    
    # BC_info > N
    # 0, 1 인덱스 > 좌표
    # 2 > 충전 범위
    # 3 > 충전량
    BC_info = [0]*N
    # 배터리에 번호에 맞는 인덱스에 정보 저장
    for i in range(N):
        BC_info[i] = list(map(int, input().split()))
        
    # 충전 > M+1
    # 초기 위치에서 충전을 아니까 충전을 먼저하고 이동을 하자
    for time in range(M+1):
        # 충전 가능한 위치 탐색 - A,B
        charge_idxs = [[], []]
        # A, B 중 누구를 돌지 
        # i : A인지 B인지
        for i in range(2):
            r, c = human_rcs[i]
            # 어떤 충전소인지 선택
            # j : 충전소 번호
            for j in range(N):
                BC_r, BC_c, coverage, amount = BC_info[j]
            
                if abs(r - BC_r) + abs(c - BC_c) <= coverage:
                    charge_idxs[i].append(j)
        
        # 최적 충전량(charge라 하자) - ㄱ,ㄴ,ㄷ
        charge = 0
        # ㄱ. A가 충전할 수 없는 경우
        # charge_idx가 비어있는 경우
        if not charge_idxs[0]:
            for i in charge_idxs[1]:
                if BC_info[i][3] > charge:
                    charge = BC_info[i][3]
        # ㄴ. B가 충전할 수 없는 경우
        elif not charge_idxs[1]:
            for i in charge_idxs[0]:
                if BC_info[i][3] > charge:
                    charge = BC_info[i][3]
        # ㄷ. A와 B 모두 충전 가능한 경우
        # 하나라도 안 됐으면 위에 걸렸을 것임 
        else:
            # i : A의 충전소 번호
            for i in charge_idxs[0]:
                # j : B의 충전소 번호
                for j in charge_idxs[1]:
                    if i == j:
                        if BC_info[i][3] > charge:
                            charge = BC_info[i][3]
                    else:
                        if BC_info[i][3] + BC_info[j][3] > charge:
                            charge = BC_info[i][3] + BC_info[j][3]
        
        answer += charge
                
        # 이동
        
        if time == M:
            break
        
        human_rcs[0][0] += dr[A[time]]
        human_rcs[0][1] += dc[A[time]]
        
        human_rcs[1][0] += dr[B[time]]
        human_rcs[1][1] += dc[B[time]]
    
    
    print(f'#{tc} {answer}')