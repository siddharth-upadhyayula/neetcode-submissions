class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res = []
        trie = {}
        
        # Trie formation
        for word in words:
            node = trie
            for c in word:
                if c not in node:
                    node[c] = {}
                node = node[c]
            node['#'] = word

        # Trie Search 
        def dfs(node, row, col):
            if row < 0 or col < 0 or row >= len(board) or col >= len(board[0]):
                return 

            c = board[row][col]
            if c not in node:
                return
                
            if '#' in node[c]:
                res.append(node[c]['#'])
                del node[c]['#']  # prevent duplicate additions

            board[row][col] = '.'
            dfs(node[c], row + 1, col)
            dfs(node[c], row - 1, col)
            dfs(node[c], row, col + 1)
            dfs(node[c], row, col - 1)
            board[row][col] = c

        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(trie, i, j)

        return res