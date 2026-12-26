num_name = ["ZRO", "ONE", "TWO", "THR", "FOR", "FIV", "SIX", "SVN", "EGT", "NIN"]

num_dict = {}

for num in num_name:
    num_dict[num] = num_name.index(num)
    
T = int(input())


for T in range(1, T+1):
    tc, nums = input().split()
    nums = int(nums)
    nums_name_list = list(map(str, input().split()))
    nums_list = []
    
    for i in nums_name_list:
        nums_list.append(num_dict[i])
        
    sorted_nums_list = sorted(nums_list)
    
    answer = []
    
    for j in sorted_nums_list:
        answer.append(num_name[j])
        
    print(tc)
    print(*(answer[p] for p in range(nums)), sep=' ')