def solution(n, m, section):
    answer = 1
    end = section[0] + m - 1
    
    for i in range(1, len(section)):
        if end < section[i]:
            answer += 1
            end = section[i] + m - 1
        else:
            continue
    return answer