# 선반의 높이 B
# 직원의 수 N
# 점원의 키 H_i 
# 직원들 : 장훈이가 없을 때 탑을 쌓아서 선반을 이용하자 !
# 그런데 탑의 높이가 높을수록 위험하기 때문에 B를 최소로 넘는 높이를 이용

def powerset(idx, total):
    global ans
    
    if idx == N:
        if total >= B:
            ans = min(total, ans)
        return
    
    if total > B:
        powerset(idx+1, total)
        return
    
    # 포함할 때
    powerset(idx+1, total + heights[idx])

    # 포함하지 않을 때
    powerset(idx+1, total)
    
    return


T = int(input())

for tc in range(1, T+1):
    N, B = map(int, input().split())
    heights = list(map(int, input().split()))
    ans = float('inf')

    powerset(0,0)

    print(f'#{tc} {ans - B}')