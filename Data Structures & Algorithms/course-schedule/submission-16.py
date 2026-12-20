class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            graph[course].append(prereq)

        done = set()     # fully explored, no cycle reachable from here
        in_path = set()  # nodes on the current DFS stack

        def has_cycle(course: int) -> bool:
            if course in in_path:
                return True
            if course in done:
                return False
            in_path.add(course)
            for neighbour in graph[course]:
                if has_cycle(neighbour):
                    return True
            in_path.remove(course)
            done.add(course)
            return False

        return not any(has_cycle(c) for c in range(numCourses))