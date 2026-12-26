import copy
import math

def seq(cnt):
    global right_sum, left_sum, count

    if cnt == N:
        count += 1
        return
    
    remaining_val = 0
    for j in weight_list:
        remaining_val += j
    remaining_len = len(weight_list)

    if left_sum >= remaining_val + right_sum:
        count += math.factorial(remaining_len) * (2 ** remaining_len)
        return

    for i in range(N):
        if visited[i]:
            continue

        num = weight_list[i]

        visited[i] = 1

        # 왼쪽에 올리기
        left_sum += num
        seq(cnt+1)
        left_sum -= num

        # 오른쪽에 올리기
        if right_sum + num <= left_sum:
            right_sum += num
            seq(cnt+1)
            right_sum -= num

        visited[i] = 0

# ------------------------------------------------------------------

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    weight_list = list(map(int, input().split()))
    weight_list.sort()

    right_sum = 0
    left_sum = 0
    count = 0
    visited = [0]*N

    seq(0)

    print(f'#{tc} {count}')
