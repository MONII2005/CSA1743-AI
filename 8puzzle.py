from collections import deque

goal = "123456780"   

moves = {0:[1,3], 1:[0,2,4], 2:[1,5],
         3:[0,4,6], 4:[1,3,5,7], 5:[2,4,8],
         6:[3,7], 7:[4,6,8], 8:[5,7]}  

def solve(start):
    start = "".join(str(x) for row in start for x in row)
    q = deque([(start, [])])
    visited = {start}

    while q:
        state, path = q.popleft()
        if state == goal:
            return path + [state]

        i = state.index("0") 
        for m in moves[i]:
            new_state = list(state)
            new_state[i], new_state[m] = new_state[m], new_state[i]
            new_state = "".join(new_state)
            if new_state not in visited:
                visited.add(new_state)
                q.append((new_state, path+[state]))
    return None


start_state = [[1,2,3],[4,0,6],[7,5,8]]
solution = solve(start_state)

if solution:
    print("Solved in", len(solution)-1, "moves")
    for s in solution:
        for i in range(0,9,3):
            print(s[i:i+3])
        print("----")
else:
    print("No solution")
