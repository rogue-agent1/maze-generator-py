#!/usr/bin/env python3
"""Maze generation (recursive backtracker) and solving (BFS)."""
import random
from collections import deque
def generate_maze(rows,cols,seed=None):
    if seed is not None:random.seed(seed)
    maze=[[1]*(2*cols+1) for _ in range(2*rows+1)]
    for r in range(rows):
        for c in range(cols):maze[2*r+1][2*c+1]=0
    visited=set();stack=[(0,0)];visited.add((0,0))
    while stack:
        r,c=stack[-1]
        neighbors=[]
        for dr,dc in[(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc=r+dr,c+dc
            if 0<=nr<rows and 0<=nc<cols and(nr,nc) not in visited:neighbors.append((nr,nc,dr,dc))
        if neighbors:
            nr,nc,dr,dc=random.choice(neighbors)
            maze[2*r+1+dr][2*c+1+dc]=0;visited.add((nr,nc));stack.append((nr,nc))
        else:stack.pop()
    return maze
def solve_maze(maze):
    rows,cols=len(maze),len(maze[0])
    start=(1,1);end=(rows-2,cols-2)
    q=deque([(start,[start])]);visited={start}
    while q:
        (r,c),path=q.popleft()
        if(r,c)==end:return path
        for dr,dc in[(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc=r+dr,c+dc
            if 0<=nr<rows and 0<=nc<cols and maze[nr][nc]==0 and(nr,nc) not in visited:
                visited.add((nr,nc));q.append(((nr,nc),path+[(nr,nc)]))
    return None
def main():
    maze=generate_maze(5,5,42);path=solve_maze(maze)
    print(f"Maze {len(maze)}x{len(maze[0])}, path length: {len(path) if path else 'none'}")
if __name__=="__main__":main()
