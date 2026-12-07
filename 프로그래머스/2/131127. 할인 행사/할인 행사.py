def solution(want, number, discount):
    answer = 0
    total = []
    
    for i in range(len(number)):
        total.extend([want[i]] * number[i])
    
    total = sorted(total)
        
    for j in range(0, len(discount)-9):
        buy = sorted(discount[j:j+10])
        if buy == total:
            answer += 1
            
    return answer