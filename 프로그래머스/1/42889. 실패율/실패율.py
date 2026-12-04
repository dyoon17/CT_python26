def solution(N, stages):
    answer = []
    fail = []
    people = len(stages)
    p = 0
    n = 0
    
    for i in range(1, N+1):
        n = stages.count(i)
        if people != 0:
            p = n / people
        else:
            p = 0
        
        fail.append(p)
        people -= n
        
    arr = sorted(range(len(fail)), key=lambda x: (-fail[x], x))
    
    for i in range(len(arr)):
        answer.append(arr[i]+1)
    
    return answer