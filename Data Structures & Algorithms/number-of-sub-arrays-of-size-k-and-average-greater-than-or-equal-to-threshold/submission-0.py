class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        currsum = 0
        count = 0
        for r in range(len(arr)):

            currsum+=arr[r]
            
            if r-l+1==k:
                if currsum//k>=threshold:
                    count+=1
                currsum-=arr[l]
                l+=1
        return count

