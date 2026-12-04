from collections import defaultdict, Counter

input_data = None
with open('/Users/isaac.cissna/isaac_repos/advent-of-code/2026/day1/data.txt') as f:
    input_data = f.read()
        
assert input_data

usable = input_data.strip().split('\n')
part1 = False
if part1:
    top3 = []  # this should be a heap but that's crazy premature optimization since n=3 so nothing matters
    counter = defaultdict(int)
    for item in usable:
        counter[item] += 1
        if item in top3:
            continue
        if len(top3) < 3:
            top3.append(item)
            continue

        min_index = min([0,1,2], key=lambda x: counter[top3[x]])

        if counter[item] > counter[top3[min_index]]:
            top3[min_index] = item
    print('answer:', top3)
    print('submit:', int(top3[0]) * int(top3[1]) * int(top3[2]))

    
else:
    incorrect = False
    if incorrect:
        class Heap:
            def __init__(self):
                self.arr = []  # list of lists (inner list is always a pair but we need it to mutable)
                self.heap_indices = {}

            def swap(self, idx1, idx2):
                item1 = self.arr[idx1][0]
                item2 = self.arr[idx2][0]
                self.heap_indices[item1], self.heap_indices[item2] = self.heap_indices[item2], self.heap_indices[item1]
                self.arr[idx1], self.arr[idx2] = self.arr[idx2], self.arr[idx1]

            def __len__(self):
                return len(self.arr)

        heap = Heap()
        print(heap.arr)
        for item in usable:
            idx = heap.heap_indices.get(item, len(heap))
            if idx == len(heap):
                heap.arr.append([item, 1])
                heap.heap_indices[item] = idx
                # bubble up:
                while idx != 0 and heap.arr[(idx - 1) // 2][1] != 1:
                    heap.swap(idx, (idx := (idx - 1) // 2))
            else:
                heap.arr[idx][1] += 1
                while True:
                    if idx * 2 + 1 < len(heap):
                        if heap.arr[idx * 2 + 1][1] < heap.arr[idx][1]:
                            if idx * 2 + 2 == len(heap) or (heap.arr[idx * 2 + 1][1] <= heap.arr[idx * 2 + 2][1]):
                                heap.swap(idx, (idx := idx * 2 + 1))
                            else:
                                heap.swap(idx, (idx := idx * 2 + 2))
                        elif idx * 2 + 2 != len(heap) and heap.arr[idx * 2 + 2][1] < heap.arr[idx][1]:
                            heap.swap(idx, (idx := idx * 2 + 2))
                        else:
                            break # children are not smaller
                    
                    else:  # no children
                        break
            if len(heap) == 6:
                pass
            print(heap.arr)
        print('answer:', heap.arr[:3])  # since 3 is a triangle number this is correct, although 50% chance unsorted
        print('submit:', int(heap.arr[0][0]) * int(heap.arr[1][0]) * int(heap.arr[2][0]))

    if not incorrect:
        lowest_yet = set()
        counter = Counter(usable)

        for _ in range(3):
            running_min = (None, float('inf'))
            
            for key, val in counter.items():
                if key in lowest_yet:
                    continue

                if val < running_min[1]:
                    running_min = (key, val)

            lowest_yet.add(running_min[0])

        
        print('answer:', (lowest_yet := list(lowest_yet)))
        print('submit:', int(lowest_yet[0]) * int(lowest_yet[1]) * int(lowest_yet[2]))




            


    # print('answer:', bottom3)
    # print('submit:', int(bottom3[0]) * int(bottom3[1]) * int(bottom3[2]))