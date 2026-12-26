import math

def search(r, c, K):
    area = []
    radius = K - 1
    
    for dr in range(-radius, radius + 1):
        max_dc = radius - abs(dr)
        for dc in range(-max_dc, max_dc + 1):
            area.append((r + dr, c + dc))
    
    return area

def in_range(r, c):
    return 0 <= r < N and 0 <= c < N

# -------------------------------------------------------------------\

T = int(input())

for tc in range(1, T+1):
    N, M = map(int, input().split())
    vil = [list(map(int, input().split())) for _ in range(N)]
    ans = 0
    
    max_K = N+1 if N % 2 == 0 else N

    # K의 범위?
    for K in range(max_K,1,-1):
        max_cnt = 0

        for r in range(N):
            for c in range(N):
                search_area = search(r,c,K)
                cnt = 0

                for sr, sc in search_area:
                    if in_range(sr, sc):
                        if vil[sr][sc] == 1:
                            cnt += 1
                
                # 고객 수와 드는 비용 비교
                cost = K*K + (K-1)*(K-1)
                earning = cnt*M

                # 제공 가능 하면 저장
                if earning >= cost:
                    max_cnt = max(cnt, max_cnt)
        # 존재하면 스톱

        if max_cnt:
            ans = max_cnt
            break

    print(f'#{tc} {ans}')