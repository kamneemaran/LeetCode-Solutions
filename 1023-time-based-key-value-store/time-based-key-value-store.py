class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.store:
            self.store[key].append((timestamp, value))
        else:
            self.store[key] = [(timestamp, value)]
        

    def _binary_search(self, arr, t):
        left = 0
        right = len(arr)-1
        largest = ""
        
        while left <= right:
            mid = (left+right)//2
            
            if arr[mid][0] == t:
                return arr[mid][1]
            elif arr[mid][0] < t:
                largest = arr[mid][1]
                left = mid+1
            else:
                right = mid-1
        return largest

    def get(self, key: str, timestamp: int) -> str:
        if key in self.store:
            value = self.store[key]
            return self._binary_search(value, timestamp)
        return ""
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)