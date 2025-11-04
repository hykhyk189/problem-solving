from typing import List
from queue import Queue

class Router:

    def __init__(self, memoryLimit: int):
        self.memoryLimit = memoryLimit
        self.queue_packets = Queue(maxsize=memoryLimit) # (source, destination, timestamp)
        self.set_packets = set() # (source, destination, timestamp)
        self.cnt_packets = {} # [dest] = timestamp list

        

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        # check if duplicate
        if (source, destination, timestamp) in self.set_packets:
            return False
        
        # no dupcliate -> add packet to self.packets
        self.set_packets.add((source, destination, timestamp))
        if self.queue_packets.full():
            oldest_packet = self.queue_packets.get()
            self.set_packets.remove(oldest_packet)
            self.cnt_packets[oldest_packet[1]].remove(oldest_packet[2])
        
        self.queue_packets.put((source, destination, timestamp))
        
        if destination not in self.cnt_packets.keys():
            self.cnt_packets[destination] = [timestamp]
        else:
            self.cnt_packets[destination].append(timestamp)
            self.cnt_packets[destination].sort()
        # if length exceed memoryLimit, remove the oldest packet
        return True
        

    def forwardPacket(self) -> List[int]:
        # if legnth = 0, return []
        if self.queue_packets.empty():
            return []

        # else, pop the oldest packet(first in heapq) and return [source, destination, timestamp]
        packet = self.queue_packets.get()
        self.set_packets.remove(packet)
        self.cnt_packets[packet[1]].remove(packet[2])
        return [packet[0], packet[1], packet[2]]
        

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        if destination not in self.cnt_packets.keys():
            return 0
        
        target_packets:list = self.cnt_packets[destination]
        start = binarySearch_start(target_packets, startTime)
        end = binarySearch_end(target_packets, endTime)

        print(start, " ", end)
        print(target_packets)

        return end - start
        
def binarySearch_start(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left
        
def binarySearch_end(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid - 1
    return left


arr = [1, 2, 2, 3, 3]
st, end = 2, 3

print(binarySearch_start(arr, st))
print(binarySearch_end(arr, end))