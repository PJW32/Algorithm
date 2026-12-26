T = int(input())

for tc in range(1, T+1):
    
    # 1. 앞 숫자부터 있는지 확인
    # 2. 첫 숫자를 앞에서 찾으면, 뒤에 범위를 슬라이싱해서 A에 덮어씌우기
    # 3. 뒤에 범위에서 다시 두 번째 숫자 찾기
    
    answer = 'YES'
    
    N, M = map(int, input().split())
    A = list(map(int, input().split))
    B = list(map(int, input().split))
    
    for number in B:
        if number not in A:
            answer = 'NO'
            break
        
        # index 내부에서 반복문이 돌아서 메모리 낭비 
        idx = A.index(number)
        A = A[idx+1:]
            
    
    print(f"#{tc} {answer}")