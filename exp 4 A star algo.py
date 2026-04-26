import heapq
import math

def heuristic(a,b):
    return (abs(a[0]-b[0])+abs(a[1]-b[1]))

def a_star(start,goal,grid):
    
    open_list=[]
    heapq.heappush(open_list,(0,start))
    parent={}
    g_cost={start:0}
    moves=[(-1,0),(1,0),(0,-1),(0,1)]
    
    while open_list:
        _,current=heapq.heappop(open_list)
        
        if current==goal:
            path=[]
            
            while current in parent:
                path.append(current)
                current=parent[current]
            path.append(start)
            return path[::-1]
    
        for move in moves:
            next_cell=(current[0]+move[0],current[1]+move[1])
            
            if (0<=next_cell[0]<len(grid) and
                0<=next_cell[1]<len(grid[1]) and
                grid[next_cell[0]][next_cell[1]]==0):
                
                tentative_g=g_cost[current]+1
                
                if next_cell not in g_cost or tentative_g<g_cost[next_cell]:
                    g_cost[next_cell]=tentative_g
                    f_cost=tentative_g+heuristic(next_cell,goal)
                    heapq.heappush(open_list,(f_cost,next_cell))
                    parent[next_cell]=current
    
    return False

grid = [
    [0,0,0,0,0,0],
    [1,1,1,0,1,0],
    [0,0,0,0,1,0],
    [0,1,1,1,1,0],
    [0,0,0,0,0,0],
    [0,1,1,0,1,1],
    [0,0,0,0,0,0]
]

start=(0,0)
goal=(6,5)
path=a_star(start,goal,grid)
print(path)
