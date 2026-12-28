class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l=0
        r=len(matrix)-1
        while l<=r:
            mid=(l+r)//2

            if matrix[mid][0]<=target<=matrix[mid][-1] :
                nl=0
                nr=len(matrix[mid])-1
                while nl<=nr:
                    colmid=(nl+nr)//2
                    if target== matrix[mid][colmid]:
                        return True
                    elif target >=matrix[mid][colmid]:
                        nl=colmid+1
                    else:
                        nr=colmid-1
                return False
            else:
                if target>matrix[mid][-1]:
                    l=mid+1
                elif target<matrix[mid][0]:
                    r=mid-1
        return False
            




                
                