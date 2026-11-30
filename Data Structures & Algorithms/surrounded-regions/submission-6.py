class Solution:
    from collections import deque
    def solve(self, board: List[List[str]]) -> None:
        seen = set()
        
        def neighbors(node):
            x = node[0]
            y = node[1]
            list1 = []
            if x != 0:
                list1.append((x-1, y))
            if x != len(board) - 1:
                list1.append((x+1,y))
            if y!=0:
                list1.append((x,y-1))
            if y!=len(board[0])-1:
                list1.append((x,y+1))
            return list1
        

        def bfs(start):
            dq = deque()
            dq.append(start)
            seen.add(start)
            localseen = set()
            localseen.add(start)
            touchEdge = False
            
            while dq:
                curr = dq.popleft()
                if curr[0] == 0 or curr[0] == len(board) - 1 or curr[1] == 0 or curr[1] == len(board[0]) - 1:
                    touchEdge = True
                for n in neighbors(curr):
                    if n not in seen:
                        if board[n[0]][n[1]] == "O":
                            seen.add(n)
                            localseen.add(n)
                            dq.append(n)
            
            if not touchEdge:
                for n in localseen:
                    x = n[0]
                    y = n[1]
                    board[x][y] = "X"
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if (i,j) not in seen:
                    if board[i][j] == "O":
                        bfs((i,j))
        
