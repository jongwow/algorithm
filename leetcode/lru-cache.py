from collections import deque

# class LRUCache:
#     def __init__(self, capacity: int):
#         self.key_value = {}  # {KEY: VALUE}
#         self.key_index = {}  # {KEY: IDX}
#         self.index_key = {}  # {IDX: KEY}
#         self.key_hit = []  # [IDX:HIT]
#         self.capacity = capacity
#         self.count = 0
#         pass

#     def get(self, key: int) -> int:
#         if key in self.key_value:
#             idx = self.key_index[key]
#             self.key_hit[idx] += 1
#             return self.key_value[key]
#         return -1

#     def put(self, key: int, value: int) -> None:
#         if key in self.key_value:
#             self.key_value[key] = value
#             idx = self.key_index[key]
#             self.key_hit[idx] = 0
#             self.index_key[idx] = key
#             return
#         if len(self.key_hit) == self.capacity:
#             lowest_idx = 0
#             idx = 0
#             while 0 < len(self.key_hit) and idx < len(self.key_hit):
#                 if self.key_hit[idx] < self.key_hit[lowest_idx]:
#                     lowest_idx = idx
#                 idx += 1
#             old_key = self.index_key[lowest_idx]
#             del self.key_value[old_key]
#             del self.index_key[lowest_idx]
#             del self.key_index[old_key]
#             self.key_hit.pop()

#             self.key_value[key] = value
#             self.key_hit.append(0)
#             self.index_key[len(self.key_hit)-1] = key
#             self.key_index[key] = len(self.key_hit)-1
#             return
#         else:
#             self.key_value[key] = value
#             self.key_hit.append(0)

#             self.key_index[key] = len(self.key_hit)-1
#             self.index_key[len(self.key_hit)-1] = key
#             return
#         # TODO: EVIT
#         # TODO: UPDATE
#         # UPDATE

#         # Your LRUCache object will be instantiated and called as such:
#         # obj = LRUCache(capacity)
#         # param_1 = obj.get(key)
#         # obj.put(key,value)


class LRUCache:
    def __init__(self, capacity: int):
        self.key_value = {}  # {KEY: VALUE}
        self.key_hit = {}  # [IDX:HIT]
        self.capacity = capacity

    def hook(self):
        for idx in self.key_hit.keys():
            self.key_hit[idx] += 1

    def get(self, key: int) -> int:
        self.hook()
        if key in self.key_value:
            self.key_hit[key] += 1
            return self.key_value[key]
        return -1

    def put(self, key: int, value: int) -> None:
        self.hook()
        if key in self.key_value:
            self.key_value[key] = value
            self.key_hit[key] = 1
        elif len(self.key_value) == self.capacity:
            l_k = None
            l_v = None
            for (kk, vv) in self.key_hit.items():
                if l_v == None:
                    l_v = vv
                    l_k = kk
                if vv < l_v:
                    l_v = vv
                    l_k = kk
            del self.key_hit[l_k]
            del self.key_value[l_k]
        self.key_hit[key] = 1
        self.key_value[key] = value

        print(self.key_value)


c = LRUCache(2)
c.put(1, 1)
print('c.put(1,1)')
c.put(2, 2)
print('c.put(2,2)')
print('c.get(1)=', c.get(1))
print('c.put(3,3)')
c.put(3, 3)
print('c.get(2)=', c.get(2))
print('c.put(4,4)')
c.put(4, 4)
print('c.get(1)=', c.get(1))
print('c.get(3)=', c.get(3))
print('c.get(4)=', c.get(4))
