from collections import deque

def min_ops(a: list[int]) -> int:
    n = len(a)
    
    s = tuple(a) 
    g = tuple(range(n))
    
    if s == g:
        return 0

    mv = []
    for i in range(n):
        for j in range(i + 1, n + 1):
            In = j - i
            for k in range(n - In + 1):
                if k == i: 
                    continue
                mv.append((i, j, k))

    q1 = deque([s])
    d1 = {s: 0}
    
    q2 = deque([g])
    d2 = {g: 0}

    def apply_move(state, i, j, k):
        b = state[i:j]
        r = state[:i] + state[j:]
        y = r[:k] + b + r[k:]
        return y

    while q1 and q2:
        if len(q1) <= len(q2):
            q_self, d_self, d_other = q1, d1, d2
        else:
            q_self, d_self, d_other = q2, d2, d1
        
        for _ in range(len(q_self)):
            x = q_self.popleft()
            dx = d_self[x]
            
            for i, j, k in mv:
                y = apply_move(x, i, j, k)
                
                if y in d_self:
                    continue
                
                nd = dx + 1
                
                if y in d_other:
                    return nd + d_other[y]
                
                d_self[y] = nd
                q_self.append(y)
    
    return 0

def main():
    import sys
    input_lines = sys.stdin.read().splitlines()
    
    if not input_lines:
        return

    try:
        n = int(input_lines[0].strip())
        
        start_sh = 2
        sh = input_lines[start_sh : start_sh + n]
        
        start_og = start_sh + n + 1
        og = input_lines[start_og : start_og + n]
        
    except (ValueError, IndexError):
        return

    mp = {val: i for i, val in enumerate(og)}

    a = [mp[sh_val] for sh_val in sh]

    print(min_ops(a))

if __name__ == "__main__":
    main()