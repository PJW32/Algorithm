T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for tc in range(1, T + 1):
    N = int(input())
    numbers = list(map(int, input()))
    
    def counting_sort(Data):
        
        counts = [0]*10
        
        for i in range(len(Data)):
            counts[Data[i]] += 1
            
        # for i in range(1, k+1):
        #     counts[i] += counts[i-1]
            
        # for i in range(len(Data)-1, -1, -1):
        #     counts[Data[i]] -= 1
        #     Temp[counts[Data[i]]] = Data[i]
        
        max_value = 0
        max_idx = 0
        
        for j in range(10):
            if counts[j] >= max_value:
                max_value = counts[j]
                max_idx = j
        
        return max_value, max_idx
    
    max_value, max_idx = counting_sort(numbers)
    
    print(f"#{tc} {max_idx} {max_value}")