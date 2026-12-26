
T = int(input())
for tc in range(1,T+1):
    nums = list(map(int, input().split()))
    
    answer = 0
    
    for num in nums:
        if num % 2 == 1:
            answer += num
    
    print(f"#{tc} {answer}")