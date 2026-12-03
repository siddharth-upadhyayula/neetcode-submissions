class Solution:
    def lenLongestFibSubseq(self, arr: List[int]) -> int:

        s = set(arr)
        res = 0
        
        for i in range(len(arr)):
            for j in range(i+1, len(arr)):
                x,y = arr[i], arr[j]
                length =2
                while x+y in s:
                    x,y = y, x+y
                    length +=1
                if length>2:
                    res = max(res, length)
        return res
                
