class Solution:
    def maxArea(self, heights: List[int]) -> int:
        s = 0
        l = len(heights)
        e = l - 1
        ma = min( heights[s] , heights[e] ) * ( e - s)
        while s < e :
            
            if heights[s] < heights[e]:
                s += 1
            else:
                e -= 1
            a = min( heights[s] , heights[e] ) * ( e - s)
            ma = max( ma , a)
        return ma




           



            



        

        