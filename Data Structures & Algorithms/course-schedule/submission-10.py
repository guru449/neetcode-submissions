class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        preMap = {i : [] for i in range(numCourses)}

        for pre in prerequisites:
            preMap[pre[0]].append(pre[1])
        
        visitSet = set()
        def dfs(crs):
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True
            visitSet.add(crs)
            for course in preMap[crs]:
                if not dfs(course):
                    return False
            visitSet.remove(crs)
            preMap[crs] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True

        