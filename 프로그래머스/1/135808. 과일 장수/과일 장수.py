def solution(k, m, score):
    answer = 0
    
    score = sorted(score)
    
    if len(score) % m == 0:
        for i in range(len(score)//m):
            answer += m * score[i * m]
    else:
        for i in range(len(score)//m):
            answer += m * score[(len(score)%m) + m * i]
            
    
    
    return answer