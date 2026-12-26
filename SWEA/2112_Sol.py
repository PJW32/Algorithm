def test_film():
    # 통과 시 True
    # 실패 시 False
    for c in range(W):
        count = 0
        # 이전 값과 비교를 할 때
        # 0과 1이 아닌 값이여야 첫 값이 갱신될 것이다
        before = -1
        for r in range(D):
            if films[r][c] != before:
                count = 1
            else:
                count += 1
                # 중간에 K를 넘으면 바로 탈출
                if count >= K:
                    break
            # 이전 값과 같은지 확인
            before = films[r][c]
        # 해당 열이 K보다 연속된 수가 없는 경우
        if count < K:
            return False
                    
    return True
            
def comb(count, idx):
    global answer
    
    if test_film():
        answer = count
        
    if count >= answer-1:
        return
    
    for i in range(idx, D):
        backup = films[i]
        # A로 대체 해서 한번 수행하기
        films[i] = A
        comb(count+1, i+1)
        # A로 대체 했던걸 B로 바로 대체하기
        films[i] = B
        comb(count+1, i+1)
        # 다시 재귀로 복귀 할 때, backup으로 대체
        films[i] = backup

T = int(input())
# W의 최댓값으로 반복 범위를 설정
# films 보다 가로로 길어도 무관함
A = [0]*20
B = [1]*20

for tc in range(T):
    # D:두께, W:가로크기, K:합격기준
    D, W, K = map(int, input().split())
    # 0:A, 1:B 로 치환됨
    films = [list(map(int, input().split())) for _ in range(D)]
    
    # 교체하는 최소 필름 수 인데, 전체 높이가 최대가 될 것임
    answer = K
    
    comb(0,0)
    
    print(f'#{tc} {answer}')