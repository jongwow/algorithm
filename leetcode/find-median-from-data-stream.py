from heapq import heappush, heappop


class MedianFinderV1:

    def __init__(self):
        self.data = []

    def addNum(self, num: int) -> None: z
    # data 에 넣고, data 를 정렬해.
    self.data.append(num)
    return

    def findMedian(self) -> float:
        self.data.sort()
        if len(self.data) % 2 == 0:
            return (self.data[len(self.data) // 2] + self.data[len(self.data) // 2 - 1]) / 2
        else:
            return self.data[len(self.data) // 2]


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()


class MedianFinder:
    def __init__(self):
        # max heap for the smaller half
        self.small = []
        # min heap for the larger half
        self.large = []

    def addNum(self, num: int) -> None:
        # Always add to small first, negate to simulate max heap
        heappush(self.small, -num)

        # Make sure every element in small <= large
        if self.small and self.large and -self.small[0] > self.large[0]:
            val = -heappop(self.small)
            heappush(self.large, val)

        # Handle uneven size
        if len(self.small) > len(self.large) + 1:
            val = -heappop(self.small)
            heappush(self.large, val)
        if len(self.large) > len(self.small):
            val = heappop(self.large)
            heappush(self.small, -val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2


class MedianFinder:

    def __init__(self):
        self.data = []

    def addNum(self, num: int) -> None:

    def findMedian(self) -> float:

        # Your MedianFinder object will be instantiated and called as such:
        # obj = MedianFinder()
        # obj.addNum(num)
        # param_2 = obj.findMedian()
