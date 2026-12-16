
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for file in os.listdir('/input'):
    sys.stdout = open('/output/' + file[:-2] + 'out', 'w')
    for line in re.findall(r"[SE#.]\D*", open('/input/' + file).read()):
        line += '#' * (line.find('\n') + 1)
        start = line.find('S')
        dist = [-1] * len(line)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node + line.find('\n') + 1, node - line.find('\n') - 1:
                if line[nxt] > '#' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('E')])