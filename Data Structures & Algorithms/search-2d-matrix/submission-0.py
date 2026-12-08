class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def finder(matrix,t):
            nr=len(matrix)
            nc=len(matrix[0])
            n=nr*nc
            s=0
            e=n-1
            while s<=e:
                m=(s+e)//2
                r=m//nc
                c=m%nc
                if matrix[r][c]==t:
                    return True
                elif matrix[r][c]<t:
                    s=m+1
                else:
                    e=m-1
            return False
        return finder(matrix,target)


