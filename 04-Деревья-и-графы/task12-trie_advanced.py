class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.word = None
        self.count = 0


class AdvancedTrie:
    def __init__(self):
        self.root = TrieNode()
        self.total_words = 0

    def insert(self, word):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.count += 1
        
        if not node.is_end_of_word:
            self.total_words += 1
        
        node.is_end_of_word = True
        node.word = word

    def search(self, word):
        node = self._find_node(word.lower())
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix):
        return self._find_node(prefix.lower()) is not None

    def count_words_with_prefix(self, prefix):
        node = self._find_node(prefix.lower())
        if node is None:
            return 0
        return node.count

    def get_all_words_with_prefix(self, prefix):
        words = []
        node = self._find_node(prefix.lower())
        
        if node is not None:
            self._collect_all_words(node, words)
        
        return words

    def _collect_all_words(self, node, words):
        if node.is_end_of_word:
            words.append(node.word)
        
        for child in node.children.values():
            self._collect_all_words(child, words)

    def delete(self, word):
        def _delete_helper(node, word, index):
            if index == len(word):
                if not node.is_end_of_word:
                    return False
                
                node.is_end_of_word = False
                node.word = None
                node.count -= 1
                self.total_words -= 1
                
                return len(node.children) == 0
            
            char = word[index]
            if char not in node.children:
                return False
            
            should_delete_child = _delete_helper(node.children[char], word, index + 1)
            
            node.count -= 1
            
            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end_of_word
            
            return False
        
        _delete_helper(self.root, word.lower(), 0)

    def _find_node(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def __len__(self):
        return self.total_words

    def visualize(self, node=None, prefix="", is_tail=True, current_prefix=""):
        if node is None:
            node = self.root
            print("Структура Trie:")
        
        if node != self.root:
            marker = "└── " if is_tail else "├── "
            word_marker = f" [СЛОВО: {node.word}]" if node.is_end_of_word else ""
            count_marker = f" (счётчик: {node.count})" if node.count > 0 else ""
            print(f"{prefix}{marker}{current_prefix[-1] if current_prefix else ''}{word_marker}{count_marker}")
        
        children = list(node.children.items())
        for i, (char, child) in enumerate(children):
            is_last = (i == len(children) - 1)
            extension = "    " if is_tail else "│   "
            new_prefix = prefix + (extension if node != self.root else "")
            self.visualize(child, new_prefix, is_last, current_prefix + char)


if __name__ == "__main__":
    trie = AdvancedTrie()
    
    words = [
        "cat", "cats", "caterpillar", "car", "card", "care",
        "dog", "dogs", "dodge", "door", "dorm"
    ]
    
    print("Вставка слов:")
    for word in words:
        trie.insert(word)
        print(f"  Вставлено '{word}'")
    
    print(f"\nВсего слов в trie: {len(trie)}")
    
    print("\nВизуализация Trie:")
    trie.visualize()
    
    print("\n" + "="*50)
    prefixes = ["ca", "do", "cat", "x"]
    
    for prefix in prefixes:
        count = trie.count_words_with_prefix(prefix)
        words_list = trie.get_all_words_with_prefix(prefix)
        print(f"\nПрефикс '{prefix}':")
        print(f"  Количество: {count}")
        print(f"  Слова: {words_list}")
    
    print("\n" + "="*50)
    print("\nПоиск конкретных слов:")
    test_words = ["cat", "cats", "category", "dog", "puppy"]
    for word in test_words:
        found = trie.search(word)
        print(f"  '{word}': {'Найдено' if found else 'Не найдено'}")
    
    print("\n" + "="*50)
    print("\nУдаление 'cats'...")
    trie.delete("cats")
    print(f"Всего слов после удаления: {len(trie)}")
    
    print("\nСлова с префиксом 'cat' после удаления:")
    words_list = trie.get_all_words_with_prefix("cat")
    print(f"  {words_list}")
    
    print("\nКоличество слов с префиксом 'ca':")
    count = trie.count_words_with_prefix("ca")
    print(f"  Количество: {count}")
