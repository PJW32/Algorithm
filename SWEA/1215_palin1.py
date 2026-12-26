T = 10

# 10개의 TC에 대해 수행
for tc in range(1, T+1):
    
    # 입력 받기
    N = int(input())
    arr = [list(map(str, input())) for _ in range(8)]
    
    count = 0
    
    # array에서 4개씩 탐색하기 (행 방향)
    for r in range(8):
        for c in range(9-N):
            word = arr[r][c:c+N]
            
            # print(word)
            
            if word == word[::-1]:
                count += 1
    
            # # 숫자가 짝수일 때
            # if len(word) % 2 == 0:
            #     if word[:len(word)//2] == word[:-((len(word)//2)+1):-1]:
            #         count += 1
    
            # # 숫자가 홀수일 때
            # if len(word) % 2 == 1:
            #     if word[:(len(word)-1)//2] == word[:-((len(word)+1)//2):-1]:
            #         count += 1
                    
    # array에서 4개씩 탐색하기 (열 방향)
    for r in range(9-N):
        for c in range(8):
            # word = list([arr[r+i][c] for i in range(4)]
                        
            word = list(''.join(arr[r+i][c] for i in range(N)))
            
            # print(word)
            
            if word == word[::-1]:
                count += 1
            # # 숫자가 짝수일 때
            # if len(word) % 2 == 0:
            #     if word[:len(word)//2] == word[:-((len(word)//2)+1):-1]:
            #         count += 1
    
            # # 숫자가 홀수일 때
            # if len(word) % 2 == 1:
            #     if word[:(len(word)-1)//2] == word[:-((len(word)+1)//2):-1]:
            #         count += 1
                    
    print(f'#{tc} {count}')