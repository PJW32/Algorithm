T = int(input())
for tc in range(1, T+1):
    N = int(input())
    list_price = list(map(int, input().split()))
    
    tmp_p, res = 0,0 
    
    while(list_price):
        p = int(list_price.pop())
        
        if p >= tmp_p:
            tmp_p = p
            continue
        
        res += tmp_p - p
    
    print(f"#{tc} {res}")