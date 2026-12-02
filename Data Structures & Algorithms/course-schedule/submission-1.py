class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visit = set()
        list = {i: [] for i in range(numCourses)}

        for course, pre in prerequisites:
            list[course].append(pre)

        def dfs(course):
            if course in visit:
                return False
            if not list[course]:
                return True
            
            visit.add(course)
            for pre in list[course]:
                if not dfs(pre):
                    return False
                
            visit.remove(course)
            list[course] = []
            return True
        
        for key, value in list.items():
            if not dfs(key):
                return False
        
        return True


        


        
        