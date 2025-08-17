# Desiging LRU Cache in Python

LRU stands for Least Recently Used. LRU Cache is a type of cache replacement policy that evicts the least recently accessed item when the cache reaches its capacity.

> “If you haven’t used something for a while, you probably won’t need it soon.”

## Demo

```python
put(1, A)   # cache state: {1:A}
put(2, B)   # cache state: {1:A, 2:B}
put(3, C)   # cache state: {1:A, 2:B, 3:C}
get(1)      # cache state: {2:B, 3:C, 1:A} | access key 1 → makes it most recently used
put(4, D)   # key 2 is least recently used → evict it
```
