def solution(today, terms, privacies):
    answer = []
    T = []
    
    today = today.split('.')
    td = int(today[0]) * 12 * 28 + int(today[1]) * 28 + int(today[2])
    
    for term in terms:
        term = term.split()
        T.append(term)
    
    for i, priv in enumerate(privacies):
        priv = priv.split()
        priv[0] = priv[0].split('.')
        
        ymd = int(priv[0][0]) * 12 * 28 + int(priv[0][1]) * 28 + int(priv[0][2])
        
        for t in T:
            if t[0] == priv[1]:
                ymd += int(t[1]) * 28
                
        if td >= ymd:
            answer.append(i + 1)                    
    
    return answer