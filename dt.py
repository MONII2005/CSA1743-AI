
game_tree = [
    [3, 5, 6],
    [2, [0, -1], 4],
    [9, 1, 2]
]

def alpha_beta(node, depth, alpha, beta, maximizingPlayer):
    if isinstance(node, int): 
        return node

    if maximizingPlayer:
        max_eval = -float('inf')
        for child in node:
            eval = alpha_beta(child, depth + 1, alpha, beta, False)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:  
                break
        return max_eval
    else:  
        min_eval = float('inf')
        for child in node:
            eval = alpha_beta(child, depth + 1, alpha, beta, True)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:  
                break
        return min_eval

best_value = alpha_beta(game_tree, 0, -float('inf'), float('inf'), True)
print("Optimal value for the maximizer:", best_value)
