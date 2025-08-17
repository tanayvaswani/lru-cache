from entities import LRUCache


class LRUCacheInAction:
    @staticmethod
    def run():
        cache: LRUCache[str, int] = LRUCache(3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)

        print(f"Value for key a: {cache.get("a")}")
        cache.put("d", 4)
        print(f"Value for key b: {cache.get("b")}")
        print(f"Value for key d: {cache.get("d")}")
        print(f"Current state: {cache.current_state()}")


if __name__ == "__main__":
    LRUCacheInAction.run()
