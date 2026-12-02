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

            nxt_node = node[c]
            if '#' in nxt_node:
                res.append(nxt_node['#'])
                del nxt_node['#']  # prevent duplicate additions

            board[row][col] = '.'
            dfs(nxt_node, row + 1, col)
            dfs(nxt_node, row - 1, col)
            dfs(nxt_node, row, col + 1)
            dfs(nxt_node, row, col - 1)
            board[row][col] = c

        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(trie, i, j)

        return res