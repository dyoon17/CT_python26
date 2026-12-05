from collections import deque

def solution(priorities, location):
    answer = 0
    
    q = deque(enumerate(priorities))
    
    while q:
        m = max(v for i, v in q)
        idx, num = q.popleft()
        
        if num == m:
            answer += 1
            if idx == location:
                return answer
        else:
            q.append((idx, num))
            
    