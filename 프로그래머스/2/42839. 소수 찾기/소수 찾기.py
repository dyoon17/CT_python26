from itertools import permutations

def solution(numbers):
    answer = 0
    arr = []
    
    for i in range(1, len(numbers)+1):
        for p in permutations(numbers, i):
            arr.append(int(''.join(p)))
            
    l = set(arr)

    for num in l:
        if num < 2:
            continue
        is_prime = True
        
        for i in range(2, int(num**0.5)+1):
            if num % i == 0:
                is_prime = False
                break
            
        if is_prime == True:
            answer += 1
            
    return answer