class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def finder(n,t):
            l=len(n)
            
            s=0
            e=l-1
            
            while e>=s:
                m=(s+e)//2
                if n[m]==t:
                    return m
                elif n[m]>t:
                    e=m-1
                else:
                    s=m+1
            return -1
        return finder(nums,target)
        


        