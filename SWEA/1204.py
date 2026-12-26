T = int(input())
for tc in range(1, T+1):
    N = int(input())
    scores = list(map(int, input().split()))
    
    count = [0] * 101
    
    for score in scores:
        count[score] += 1
    
    max_count = max(count)
    
    answer = 0
    for i in range(101):
        if count[i] == max_count:
            answer = i
    
    
    print(f"#{tc} {answer}")