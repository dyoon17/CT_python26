def solution(sizes):
    answer = 0
    l = 0
    w = 0
    
    for size in sizes:    
        l = max(l, min(size))
        w = max(w, max(size))
    
    answer = l * w
    
    return answer