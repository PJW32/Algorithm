# 모든 섬 연결
# 비용 최소 
# 간선의 수 제한 X => 완전 그래프를 고려해야 함 
# MST prim : 정점을 기준으로 확장, 
#            갈 수 있는 노드중 가장 가중치가 적은 노드를 먼저 선택

from heapq import heappop, heappush

def prim():
    # (비용, 노드) 형태로 저장 
    # 0번 노드 부터 시작한다고 생각
    pq = [(0, 0)]
    # 방문 여부 체크 필요
    visited = [0] * N 
    min_cost = 0

    # 현재까지 노드 별 최소 비용을 저장 
    dists = [float('inf')] * N
    dists[0] = 0

    while pq:
        cost, node = heappop(pq)

        if visited[node]:
            continue

        # node로 가는 길을 확정
        visited[node] = 1
        min_cost += cost 

        # 모든 섬에 연결될 수 있음을 고려해서
        # 다음 노드 후보 모두 조사해야 함
        for next_node in range(N):
            if visited[next_node]:
                continue

            # node -> next_node 거리 계산
            # (x좌표 차이 **2) + (y좌표 차이 **2) * tax
            dx = x_list[next_node] - x_list[node]
            dy = y_list[next_node] - y_list[node]
            next_cost = (dx * dx + dy * dy) * tax

            # 더 작은 비용으로 next_node로 갈 수 있을 때만 pq에 넣자 !
            # 코드의 사소한 비효율을 개선하는 방법 
            if next_cost < dists[next_node]:
                dists[next_node] = next_cost
                heappush(pq, (next_cost, next_node))

    return round(min_cost)


T = int(input())

for tc in range(1, T+1):
    N = int(input())
    x_list = list(map(int, input().split()))
    y_list = list(map(int, input().split()))
    tax = float(input())

    min_result = prim()

    print(f'#{tc} {min_result}')