def solution(k, score):
    answer = []
    stack = []        
    
    for i in range(len(score)):
        stack.append(score[i])
        stack = sorted(stack)
        
        if len(stack) > k:
            del stack[0]
        
        answer.append(stack[0])
        
    return answer