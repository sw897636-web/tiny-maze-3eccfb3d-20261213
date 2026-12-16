
import os
import re
import sys
from collections import deque
for rows in os.listdir('/input'):
    sys.stdout = open('/output/' + rows[:-2] + 'out', 'a')
    for rows in re.split(r'\d+ \d+\n', open('/input/' + rows).read()) [1:]:
        rows = rows + '\n' * len(rows)
        start = rows.find('E')
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + rows.find('\n') + 1, node - rows.find('\n') - 1, node - 1, node + 1:
                  if rows[nxt]>'#'and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')])