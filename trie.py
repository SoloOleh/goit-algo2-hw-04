from typing import Dict, Iterable, List, Optional


class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end_of_word: bool = False
        self.value: Optional[object] = None


class Trie:

    def __init__(self) -> None:
        self.root = TrieNode()

    def put(self, key: str, value) -> None:
        if not isinstance(key, str):
            raise TypeError("key must be a string")
        node = self.root
        for ch in key:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end_of_word = True
        node.value = value

    def get(self, key: str):
        if not isinstance(key, str):
            raise TypeError("key must be a string")
        node = self.root
        for ch in key:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node.value if node.is_end_of_word else None

    def _collect_from(self, node: TrieNode, prefix: str) -> Iterable[str]:
        stack: List[tuple[TrieNode, str]] = [(node, prefix)]
        while stack:
            cur, built = stack.pop()
            if cur.is_end_of_word:
                yield built
            for ch, child in cur.children.items():
                stack.append((child, built + ch))

    def keys(self) -> List[str]:
        return list(self._collect_from(self.root, ""))

    def keys_with_prefix(self, prefix: str) -> List[str]:
        if not isinstance(prefix, str):
            raise TypeError("prefix must be a string")
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        return list(self._collect_from(node, prefix))
