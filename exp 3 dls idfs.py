# Bidirectional 
graph={
    'A':['B','C'],
    'B':['A','D','E'],
    'C':['A','F','G'],
    'D':['B'],
    'E':['B'],
    'F':['C'],
    'G':['C']
}

def dls(node,goal,limit,visited):
    if limit<0:
        return False
    
    print(node,end=" ")
    
    if node==goal:
        return True
    
    visited.add(node)
    
    for n in graph[node]:
        if n not in visited:
            if dls(n,goal,limit-1,visited.copy()):
                return True
    
    return False

def iddfs(node,goal,max_depth):
    for depth in range(max_depth+1):
        print(f"Level {depth}=",end="")
        if dls(node,goal,depth,set()):
            return True
        print()
    return False

if dls('A','F',1,set()):
    print("\nGoal found")

else:
    print("\nGoal not found")

print("-"*50)

if iddfs('D','F',2):
    print("\nGoal found")
    
else:
    print("\nGoal not found")