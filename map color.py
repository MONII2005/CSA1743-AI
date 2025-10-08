def is_safe(r, c, assign, neigh):
    return all(assign.get(n) != c for n in neigh[r])

def color_map(regions, colors, neigh, assign={}):
    if len(assign) == len(regions): 
        return assign
    r = next(x for x in regions if x not in assign)
    for c in colors:
        if is_safe(r, c, assign, neigh):
            assign[r] = c
            result = color_map(regions, colors, neigh, assign)
            if result: return result
            del assign[r]
    return None

regions = ['A', 'B', 'C']
neighbors = {'A':['B'], 'B':['A','C'], 'C':['B']}
colors = ['Red','Green']

solution = color_map(regions, colors, neighbors)
print("Solution:", solution)
