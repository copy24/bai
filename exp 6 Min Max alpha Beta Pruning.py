INF = 1000
pruned_count = 0

def alphabeta(depth,node,is_max,values,alpha,beta):
    global pruned_count
    if depth == 3:
        return values[node]
    
    if is_max:
        best =-INF
        for i in range(2):
            val=alphabeta(depth+1,node*2+i,False,values,alpha,beta)
            best=max(best, val)
            alpha=max(alpha, best)
            
            if alpha>=beta:
                pruned=2-(i+1)
                pruned_count+=pruned
                if pruned>0:
                    print("Beta Cutoff at MAX node")
                break 
        return best
    
    else:
        best=INF
        for i in range(2):
            val=alphabeta(depth+1,node*2+i,True,values,alpha,beta)
            best=min(best,val)
            beta=min(beta,best)
            
            if alpha>=beta:
                pruned=2-(i+1)
                pruned_count+=pruned
                if pruned>0:
                    print("Alpha Cutoff at MIN node")
                break 
        return best
    
values = [3, 7, 10, 9, 1, 2, 0, -1]
result = alphabeta(0, 0, True, values, -INF, INF)
print("Optimal Value:", result)
print("Number of branches pruned:", pruned_count)