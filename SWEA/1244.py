def dfs(count):
    state = ''.join(nums)
    
    # 이미 확인해본 값이라면 돌아가
    if state in visited[count]:
        return 0
    
    # 확인해보지 않은거라면 방문체크하고 시작
    visited[count].add(state)
    
    # 교환 횟수를 다 사용 했다면 해당 값을 반환
    if count == 0:
        return int(state)
    
    answer = 0
    
    # 교환할 두 자리 선택
    for i in range(len(nums)-1):
        for j in range(i+1, len(nums)):
            
            # 교환
            nums[i], nums[j] = nums[j], nums[i]
            
            answer = max(answer, dfs(count-1))
            
            # 원상복구
            nums[i], nums[j] = nums[j], nums[i]
    return answer


T = int(input())
for tc in range(1, T+1):
    num, count = input().split()
    nums = list(num)
    count = int(count)
    
    visited = [set() for _ in range(count+1)]
    
    answer = dfs(count)
    
    print(f"#{tc} {answer}")