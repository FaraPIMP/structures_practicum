class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.frequency = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency=1):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.frequency = frequency

    def search(self, word):
        node = self._find_node(word.lower())
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix):
        return self._find_node(prefix.lower()) is not None

    def _find_node(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def autocomplete(self, prefix, max_results=10):
        results = []
        node = self._find_node(prefix.lower())
        
        if node is None:
            return results
        
        self._collect_words(node, prefix.lower(), results)
        results.sort(key=lambda x: x[1], reverse=True)
        
        return results[:max_results]

    def _collect_words(self, node, current_word, results):
        if node.is_end_of_word:
            results.append((current_word, node.frequency))
        
        for char, child_node in node.children.items():
            self._collect_words(child_node, current_word + char, results)

    def delete(self, word):
        def _delete_helper(node, word, index):
            if index == len(word):
                if not node.is_end_of_word:
                    return False
                node.is_end_of_word = False
                return len(node.children) == 0
            
            char = word[index]
            if char not in node.children:
                return False
            
            should_delete_child = _delete_helper(node.children[char], word, index + 1)
            
            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end_of_word
            
            return False
        
        _delete_helper(self.root, word.lower(), 0)


class AutocompleteSystem:
    def __init__(self):
        self.trie = Trie()
        self.word_frequencies = {}

    def add_word(self, word, frequency=1):
        word = word.lower()
        if word in self.word_frequencies:
            self.word_frequencies[word] += frequency
        else:
            self.word_frequencies[word] = frequency
        
        self.trie.insert(word, self.word_frequencies[word])

    def get_suggestions(self, prefix, max_results=10):
        suggestions = self.trie.autocomplete(prefix, max_results)
        return [(word, freq) for word, freq in suggestions]

    def update_frequency(self, word):
        self.add_word(word, 1)

    def __len__(self):
        return len(self.word_frequencies)


if __name__ == "__main__":
    autocomplete = AutocompleteSystem()
    
    words_with_frequencies = [
        ("python", 100),
        ("programming", 80),
        ("program", 60),
        ("programmer", 50),
        ("programs", 40),
        ("progress", 30),
        ("project", 70),
        ("projector", 20),
        ("java", 90),
        ("javascript", 85),
        ("TypeScript", 75),
    ]
    
    print("Добавление слов в систему автодополнения...")
    for word, freq in words_with_frequencies:
        autocomplete.add_word(word, freq)
    
    print(f"Всего слов: {len(autocomplete)}\n")
    
    test_prefixes = ["pro", "prog", "py", "java", "type"]
    
    for prefix in test_prefixes:
        print(f"Автодополнение для '{prefix}':")
        suggestions = autocomplete.get_suggestions(prefix, max_results=5)
        
        if suggestions:
            for i, (word, freq) in enumerate(suggestions, 1):
                print(f"  {i}. {word} (частота: {freq})")
        else:
            print("  Подсказок не найдено")
        print()
    
    print("Обновление частоты для 'program'...")
    for _ in range(50):
        autocomplete.update_frequency("program")
    
    print("\nАвтодополнение для 'prog' после обновления:")
    suggestions = autocomplete.get_suggestions("prog", max_results=5)
    for i, (word, freq) in enumerate(suggestions, 1):
        print(f"  {i}. {word} (частота: {freq})")
    
    print("\nПоиск конкретных слов:")
    test_words = ["python", "java", "ruby", "rust"]
    for word in test_words:
        exists = autocomplete.trie.search(word)
        print(f"  '{word}': {'Найдено' if exists else 'Не найдено'}")
    
    print("\nПроверка префиксов:")
    test_prefixes_check = ["prog", "jav", "rub", "type"]
    for prefix in test_prefixes_check:
        exists = autocomplete.trie.starts_with(prefix)
        print(f"  Слова начинающиеся с '{prefix}': {'Да' if exists else 'Нет'}")
