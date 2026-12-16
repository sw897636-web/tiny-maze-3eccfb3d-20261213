
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for value in os.listdir('/input'):
    sys.stdout = open('/output/' + value[:-2] + 'out', 'w')
    for rows in re.findall(r"[SE#.]\D*", open('/input/' + value).read()):
        rows += '#' * (rows.find('\n') + 1)
        start = rows.find('S')
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node + rows.find('\n') + 1, node - rows.find('\n') - 1:
                if rows[nxt] > '#' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('E')])