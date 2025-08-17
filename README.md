# Desiging LRU Cache (Least Recently Used Cache) in Python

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

## Basic Requirements

1. The cache should be generic and support any type of key-value pair, as long as keys are hashable.
2. Supported operations: `get` and `put`.
3. If the key is not found in the cache: return `null` or `-1`.
4. An update through `put` should count as usage.
5. It must be thread-safe (used in a multi-threaded server environment).
6. Both `get` and `put` operations must run in `O(1)` time on average.

### Functional Requirements

1. Support `get(key)`: returns value if key exists, else returns `null` or `-1`.
2. Support `put(key, value)`: inserts or updates key-value pair.
3. If capacity exceeded, evict least recently used item.
4. Both `get` and `put` update recency of the item.
5. Keys and values are generic (`<K, V>`), keys must be hashable.

### Non Functional Requirements

1. Both `get` and `put` operations must run in `O(1)` time on average.
2. The implementation must be thread safe for use in concurrent environments.
3. The design should follow object oriented principles with clean separation of responsibilities.
4. The internal data structures should be optimized for speed and space within the defined constraints.

## Core Entities

LRU Cache is centered around choosing the right data structures and internal abstractions to achieve the required functionality and performance.

1. Fast Lookup [O(1)]: **HashMap** since it provides O(1) average-case lookup and update.
2. Fast Ordering: **DoublyLinkedList** since it allows fast removal and insertion of nodes from any position.
3. Maintaining postion: **Node** since it allows to keep a track of entries.
4. The main class: **LRUCache** having `get` and `put` methods.

Combine a hash map (for O(1) lookup) with a doubly linked list (to track usage order: head = most recently used, tail = least recently used). Therefore, we have 4 core entities:

- **HashMap**
- **DoublyLinkedList**
- **Node**
- **LRUCache**

### Node<K, V>

**Attributes:**

- `key: K` — unique, hashable identifier for the cache entry
- `value: V` — data or value associated with the key
- `prev: Node<K, V>` — pointer to the previous node in the doubly linked list
- `next: Node<K, V>` — pointer to the next node in the doubly linked list

**Responsibility:**

Holds a key-value pair and provides links to neighboring nodes, for updates and reordering within the doubly linked list.

### DoublyLinkedList<K, V>

**Attributes:**

- `head: Node<K, V>` — head node
- `tail: Node<K, V>` — tail node

**Methods:**

- `add_first(Node<K, V> node)` — adds a node after the head
- `remove(Node<K, V> node)` — detaches a node from its position
- `move_to_front(Node<K, V> node)` — removes and re-adds a node to the front
- `remove_last(): Node<K, V>` — removes and returns the least recently used node

**Responsibility:**

For tracking the order of cache usage and enabling constant-time (O(1)) insertion, deletion, and reordering of nodes.

### LRUCache<K, V>

**Attributes:**

- `capacity: int` — maximum number of entries allowed in the cache
- `map: Map<K, Node<K, V>>` — maps keys to their list nodes
- `dll: DoublyLinkedList<K, V>` — maintains the recency order of nodes

**Methods:**

- `get(K key): V value` — retrieves the value for the given key if present, and marks it as most recently used
- `put(K key, V value): void` — inserts or updates the value for the given key, and handles eviction (if necessary)
- `current_state(): Dict[K, V]` — returns a dictionary representing the current records in the cache

**Responsibility:**

Manages cache functionality by handling lookups, insertions, evictions, and maintaining the order of usage for access and updates.
