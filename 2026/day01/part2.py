



import sys
import heapq
from collections import Counter
list = []
for item in sys.stdin:
    list.append(int(item))


def func():

    count = Counter(list)
    heap = []

    for n, freq in count.items():
        heapq.heappush(heap, (-freq, n))
        if len(heap) > 3:
            heapq.heappop(heap)
    ans = 1
    while heap:
        freq, n = heapq.heappop(heap)
        ans *= n
    print(ans)
func()
