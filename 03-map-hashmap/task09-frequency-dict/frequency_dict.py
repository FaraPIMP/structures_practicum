import time
import re
from collections import Counter


class FrequencyDict:
    def __init__(self, hash_func=None):
        self.table = {}
        self.hash_func = hash_func or self._good_hash

    def _good_hash(self, key):
        hash_value = 0
        for char in str(key):
            hash_value = hash_value * 31 + ord(char)
        return hash_value

    def _bad_hash(self, key):
        return 1

    def add_word(self, word):
        word = word.lower()
        if word in self.table:
            self.table[word] += 1
        else:
            self.table[word] = 1

    def get_frequency(self, word):
        return self.table.get(word.lower(), 0)

    def get_top_n(self, n=10):
        sorted_words = sorted(self.table.items(), key=lambda x: x[1], reverse=True)
        return sorted_words[:n]

    def __len__(self):
        return len(self.table)


def build_frequency_dict(text, use_bad_hash=False):
    freq_dict = FrequencyDict(hash_func=FrequencyDict._bad_hash if use_bad_hash else None)
    
    words = re.findall(r'\b[a-zA-Zа-яА-Я]+\b', text.lower())
    
    for word in words:
        freq_dict.add_word(word)
    
    return freq_dict


def generate_sample_text(num_words=10000):
    words = ['the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'I',
             'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
             'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she',
             'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their', 'what']
    
    import random
    text = ' '.join(random.choices(words, k=num_words))
    return text


def benchmark_comparison():
    text = generate_sample_text(50000)
    
    print("Построение частотного словаря с ХОРОШЕЙ хеш-функцией...")
    start = time.time()
    freq_dict_good = build_frequency_dict(text, use_bad_hash=False)
    good_time = time.time() - start
    print(f"Время: {good_time:.4f} секунд")
    print(f"Уникальных слов: {len(freq_dict_good)}")
    
    print("\nПостроение частотного словаря с ПЛОХОЙ хеш-функцией...")
    start = time.time()
    freq_dict_bad = build_frequency_dict(text, use_bad_hash=True)
    bad_time = time.time() - start
    print(f"Время: {bad_time:.4f} секунд")
    print(f"Уникальных слов: {len(freq_dict_bad)}")
    
    print(f"\nРазница в производительности: {bad_time / good_time:.2f}x медленнее с плохим хешем")
    
    return freq_dict_good


if __name__ == "__main__":
    sample_text = """
    Python is an interpreted high-level general-purpose programming language.
    Python's design philosophy emphasizes code readability with its notable use
    of significant indentation. Its language constructs as well as its
    object-oriented approach aim to help programmers write clear logical code
    for small and large-scale projects. Python is dynamically typed and
    garbage-collected. It supports multiple programming paradigms including
    structured procedural and functional programming. Python is often described
    as a batteries included language due to its comprehensive standard library.
    """
    
    print("=== Построение частотного словаря ===")
    freq_dict = build_frequency_dict(sample_text)
    
    print(f"\nВсего уникальных слов: {len(freq_dict)}")
    
    print("\nТоп-10 самых частых слов:")
    for i, (word, count) in enumerate(freq_dict.get_top_n(10), 1):
        print(f"{i:2d}. '{word}': {count}")
    
    print("\n" + "="*50)
    print("=== Сравнение производительности ===")
    benchmark_comparison()
    
    print("\n" + "="*50)
    print("=== Использование Counter из Python ===")
    text = generate_sample_text(50000)
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    
    start = time.time()
    counter = Counter(words)
    counter_time = time.time() - start
    
    print(f"Время: {counter_time:.4f} секунд")
    print("\nТоп-10 из Counter:")
    for word, count in counter.most_common(10):
        print(f"  '{word}': {count}")
