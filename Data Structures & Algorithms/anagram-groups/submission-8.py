class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        i = 0
        op = {}
        for i in range(i,len(strs)):
            l = strs[i]
            x = ''.join(sorted(l))
            op.setdefault(x,[]).append(l)
            
        return [x for x in op.values()]
        
                    
                    

        