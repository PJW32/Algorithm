from collections import deque

def test(arr_test):
    global answer_check
    
    line_list = [[] for _ in range(W)]
    line_check = [0 for _ in range(W)]
    
    for c in range(W):
        for r in range(D):
            # 첫 번째 : 비어있다면 그냥 추가
            if not line_list[c]:
                line_list[c].append(arr_test[r][c])
            # 안에 값이 있다면 계속 추가
            elif arr_test[r][c] == line_list[c][0]:
                line_list[c].append(arr_test[r][c])
                # 3개가 넘는지 계속 확인
                if len(line_list[c]) >= 3:
                    line_check[c] = 1
            # 안에 값이랑 다르다면 비우고 채우기
            else:
                line_list[c] = [arr_test[r][c]]
    # 다 돌았을 때, 전부 통과가 됐다면 정답으로 인정
    if 0 not in line_check:
        answer_check = 1

def comb(ps_list, ps_num, count, idx):
    
    if count == ps_num:
        q.append(pick_nums)
        return
    
    for i in range(idx, len(ps_list)):
        pick_nums.append(ps_list[i])
        comb(ps_list, ps_num, count+1, i+1)
        pick_nums.pop()



T = int(input())

for tc in range(T):
    answer_check = 0
    ps_list=[]
    q = deque()
    pick_nums = []
    
    # D:두께, W:가로크기, K:합격기준
    D, W, K = map(int, input().split())
    # 0:A, 1:B 로 치환됨
    arr_origin = [list(map(int, input().split())) for _ in range(D)]
    
    test(arr_origin)
    
    # 부분집합 만들기
    for i in range(1, D+1):
        ps_list.append(i)
    
    for ps_num in range(1, D+1):    
        comb(ps_list, ps_num, 0, 0)
        
    print(ps_list)
    
    for a in range(10):
        Q = q.popleft()
        print(Q)
    

    
    #print(f'#{tc} {answer}')