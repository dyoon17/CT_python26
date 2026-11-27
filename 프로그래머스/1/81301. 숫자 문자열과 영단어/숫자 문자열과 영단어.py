def solution(s):
    answer = ""
    num = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    
    for i in range(len(num)):
        if num[i] in s:
            s = s.replace(num[i], str(i))
        else:
            s = s
    
    return int(s)