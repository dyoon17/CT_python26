def solution(s):
    answer = 0
    arr = []
    
    for i in range(len(s)):
        if arr == []:
            arr.append(s[i])
        elif s[i] != arr[-1]:
            arr.append(s[i])
        else:
            arr.pop()
            
    if arr == []:
        answer = 1

    return answer