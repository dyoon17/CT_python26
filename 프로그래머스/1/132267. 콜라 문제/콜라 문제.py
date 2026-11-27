def solution(a, b, n):
    answer = 0
    bottle = n
    
    while bottle >= a:
        new = b * (bottle // a)
        remain = bottle % a
        
        answer += new
        bottle = remain + new
        
    return answer