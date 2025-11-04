from typing import List
import heapq

class TaskManager:

    def __init__(self, tasks: List[List[int]]):
        self.map_tasks = {} # taskID -> (userID, priority)
        self.heap_tasks = []
        self.is_valid = {} # (userID, taskID, priority) -> bool

        for userId, taskId, priority in tasks:
            self.map_tasks[taskId] = (userId, priority)
            heapq.heappush(self.heap_tasks, (-priority, -taskId, userId))
            self.is_valid[(userId, taskId, priority)] = True

    def add(self, userId: int, taskId: int, priority: int) -> None:
        self.map_tasks[taskId] = (userId, priority)
        heapq.heappush(self.heap_tasks, (-priority, -taskId, userId))
        self.is_valid[(userId, taskId, priority)] = True

    def edit(self, taskId: int, newPriority: int) -> None:
        self.is_valid[(self.map_tasks[taskId][0], taskId, self.map_tasks[taskId][1])] = False
        self.is_valid[(self.map_tasks[taskId][0], taskId, newPriority)] = True

        self.map_tasks[taskId] = (self.map_tasks[taskId][0], newPriority)
        heapq.heappush(self.heap_tasks, (-newPriority, -taskId, self.map_tasks[taskId][0]))

    def rmv(self, taskId: int) -> None:
        self.is_valid[(self.map_tasks[taskId][0], taskId, self.map_tasks[taskId][1])] = False
        self.map_tasks.pop(taskId)

    def execTop(self) -> int:
        while self.heap_tasks:
            priority, taskId, userId = heapq.heappop(self.heap_tasks)
            print(priority, " ", taskId, " ", userId, " ", self.is_valid[(userId, -taskId, -priority)])

            priority = -priority
            taskId = -taskId
            if self.is_valid[(userId, taskId, priority)] == True:
                self.map_tasks.pop(taskId)
                self.is_valid[(userId, taskId, priority)] = False
                return userId
        
        return -1