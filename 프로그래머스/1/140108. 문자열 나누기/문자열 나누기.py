def solution(s):
    answer = 0
    x = s[0]
    same = 0
    diff = 0
    
    for i in range(len(s)):
        if same == 0 and diff == 0:
            x = s[i]
            
        if x == s[i]:
            same += 1
        else:
            diff += 1
        
        if same == diff:
            answer += 1
            same = 0
            diff = 0
            
    # 문자열이 남아잇으면 
    if same != diff:
        answer += 1
            
    return answer