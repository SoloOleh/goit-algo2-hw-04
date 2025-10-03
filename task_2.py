from trie import Trie


class Homework(Trie):

    def count_words_with_suffix(self, suffix_pattern: str) -> int:
        if not isinstance(suffix_pattern, str) or not suffix_pattern:
            raise TypeError("suffix_pattern must be a non-empty string")

        return sum(1 for word in self.keys() if word.endswith(suffix_pattern))

    def has_prefix(self, prefix_pattern: str) -> bool:
        if not isinstance(prefix_pattern, str) or not prefix_pattern:
            raise TypeError("prefix_pattern must be a non-empty string")

        return bool(self.keys_with_prefix(prefix_pattern))


if __name__ == "__main__":
    trie_structure = Homework()

    word_list = ["apple", "application", "banana", "band", "cat", "catalog"]

    for index, word in enumerate(word_list):
        trie_structure.put(word, index)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie_structure.count_words_with_suffix("e") == 1  # apple
    assert trie_structure.count_words_with_suffix("ion") == 1  # application
    assert trie_structure.count_words_with_suffix("a") == 1  # banana
    assert trie_structure.count_words_with_suffix("at") == 1  # cat
    assert trie_structure.count_words_with_suffix("og") == 1  # catalog
    assert trie_structure.count_words_with_suffix("na") == 1  # banana
    assert trie_structure.count_words_with_suffix("zzz") == 0

    # Перевірка наявності префікса
    assert trie_structure.has_prefix("app") is True  # apple, application
    assert trie_structure.has_prefix("ban") is True  # banana, band
    assert trie_structure.has_prefix("cat") is True  # cat, catalog
    assert trie_structure.has_prefix("dog") is False

    print("All checks passed!")
