import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import string
import matplotlib.pyplot as plt

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

with open('whitman-leaves.txt', 'r', encoding='utf-8') as f:
    text = f.read()

tokens = word_tokenize(text)

word_tokens = [t for t in tokens if any(ch.isalpha() for ch in t)]
print("Кількість слів у тексті:", len(word_tokens))

counter_all = Counter(w.lower() for w in word_tokens)
top10_all = counter_all.most_common(10)
print("Топ-10 слів до очищення:", top10_all)

words_all = [w for w, c in top10_all]
counts_all = [c for w, c in top10_all]

plt.figure(figsize=(10, 5))
plt.bar(words_all, counts_all)
plt.title("10 найбільш вживаних слів (до очищення)")
plt.show()

stop_words = set(stopwords.words('english'))
punct = set(string.punctuation)

clean_tokens = [
    w.lower()
    for w in tokens
    if w.isalpha() and w.lower() not in stop_words
]

counter_clean = Counter(clean_tokens)
top10_clean = counter_clean.most_common(10)
print("Топ-10 слів після очищення:", top10_clean)

words_clean = [w for w, c in top10_clean]
counts_clean = [c for w, c in top10_clean]

plt.figure(figsize=(10, 5))
plt.bar(words_clean, counts_clean)
plt.title("10 найбільш вживаних слів (після очищення)")
plt.show()
