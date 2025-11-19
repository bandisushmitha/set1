import re
from collections import defaultdict
def word_frequency(sentence):
    if not isinstance(sentence, str):
        print("Error: Input must be a string.")
        return {}
    sentence = sentence.lower()
    words = re.findall(r'\b\w+\b', sentence)
    freq = defaultdict(int)
    for word in words:
        freq[word] += 1
    return dict(freq)

sentence1 = "the cat and the hat" 
result1 = word_frequency(sentence1) 
print(f"Input 1: '{sentence1}'")
print(f"Output 1: {result1}")

print("-" * 20)

sentence2 = "Python is Fun, but Python is also powerful!"
result2 = word_frequency(sentence2)
print(f"Input 2: '{sentence2}'")
print(f"Output 2: {result2}")

print("-" * 20)
