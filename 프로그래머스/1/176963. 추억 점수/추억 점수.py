def solution(name, yearning, photo):
    answer = []
    counts = {}
    
    for i in range(len(name)):
        counts[name[i]] = yearning[i]
    
    for i in range(len(photo)):
        score = 0
        for j in range(len(photo[i])):
            if photo[i][j] in name:
                score += counts.get(photo[i][j], 0)
        answer.append(score)        
        
    return answer