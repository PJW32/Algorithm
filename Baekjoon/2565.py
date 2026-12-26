N = int(input())
inj_list = []

for n in range(N):
    new_A, new_B = map(int, input().split())
    new_C = 0

    # 반복할 범위 설정
    leng = range(len(inj_list))
    if leng == 0:
        inj_list.append([new_A, new_B, new_C])
        
    # 각 요소에서의 ABC 정의하기
    for A, B, C in zip(inj_list[leng][0], inj_list[leng][1], inj_list[leng][2]):
        if (new_A > A and new_B < B) or (new_A < A and new_B > B):
            new_C += 1
            C += 1
    
    inj_list.append([new_A, new_B, new_C])
    print(inj_list)




# -----------------------------(강사님 코드)----------------------




