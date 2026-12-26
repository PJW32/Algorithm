#--------------(강사님 풀이)-----------------------------
# DP : 부분 문제 해결로 전체 문제를 해결할 수 있는 경우

T = int(input())

for tc in range(1, T+1):
    day_cost, month_cost, quarter_cost, year_cost = map(int, input().split())
    plans = list(map(int, input().split()))

    # 초기 정답은 1년치 가격으로 하면 좋음
    answer = year_cost

    # 예시 : 7월의 가격을 정하는 경우의 수  
    # 1. 6월 가격에 일권으로 계산해 더함
    # 2. 6월 가격에 월권으로 계산해 더함
    # 3. 4월 가격에 3개월을 3개월 권으로 계산해     dd더함
    
    # 직전까지의 누적 최소와 해당 달의 가격의 합
    dp = [0] * 12
    # 1월의 경우
    dp[0] = min(month_cost, day_cost*plans[0])

    for current in range(1, 12):
        if current >= 1:
            dp[current] = dp[current-1] + min(month_cost, day_cost*plans[current])

        if current >= 2:
            dp[current] = min(dp[current], dp[current-3]+quarter_cost)

    answer = min(answer, dp[11])

    print(f'#{tc} {answer}')

