def solution(new_id):
    answer = ''
    
    for i in new_id:
        if i == '-' or i == '_' or i == '.':
            answer += i
        else:
            if i.isdigit() == True:
                answer += i
            if i.islower() == True:
                answer += i
            if i.isupper() == True:
                answer += i.lower()
                
    while '..' in answer:
        answer = answer.replace('..', '.')
            
    answer = answer.strip('.')

    if answer == '':
        answer = 'aaa'
    else:
        if 1 <= len(answer) <= 2:
            while len(answer) < 3:
                answer += answer[-1]
        elif len(answer) >= 16:
            answer = answer[:15]
            answer = answer.strip('.')
            
    return answer