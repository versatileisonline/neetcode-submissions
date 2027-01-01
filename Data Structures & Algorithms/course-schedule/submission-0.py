class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # map every course to pre req list
        premap = { i:[] for i in range(numCourses) }
        for courses, prereq in prerequisites:
            premap[courses].append(prereq)
        visit = set()
        # have a way to map [0, 1], which a is course, and prereq is b.

        # run dfs on every node, [0, n - 1]
        def dfs(course):
            if course in visit:
                return False
            if premap[course] == []:
                return True
            visit.add(course)
            for pre in premap[course]:
                if not dfs(pre): 
                    return False
            visit.remove(course)
            premap[course] = []
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True


        


