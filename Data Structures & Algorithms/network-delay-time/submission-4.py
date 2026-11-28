class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        
        children = defaultdict(list)

        for parent, child, time in times :
            children[parent].append((time, child))

        my_queue = list()
        node_timings = [10 ** 5 + 1] * (n + 1)
        visited = set()

        node_timings[k] = 0
        heapq.heappush(my_queue, (0, k))

        while my_queue :

            curr_time, curr_node = heapq.heappop(my_queue)
            visited.add(curr_node)

            if curr_time > node_timings[curr_node] : continue


            for child in children[curr_node] :
                if curr_time + child[0] >= node_timings[child[1]] : continue
                node_timings[child[1]] = curr_time + child[0]
                heapq.heappush(my_queue, (child[0] + curr_time, child[1]))

        if len(visited) != n : return -1

        return max(node_timings[1:])

            
