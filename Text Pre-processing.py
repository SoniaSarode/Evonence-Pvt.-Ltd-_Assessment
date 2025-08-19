import pandas as pd
import re

df = pd.DataFrame({
    "text": ["Hello World!!!", "Python @Pandas is GREAT.", "Clean-Text #2025 :)"]
})

df["clean_text"] = df["text"].str.lower()

df["clean_text"] = df["clean_text"].apply(lambda x: re.sub(r'[^a-z0-9\s]', '', x))

df["tokens"] = df["clean_text"].apply(lambda x: x.split())

print(df)

import nltk
nltk.download('punkt')

from nltk.tokenize import word_tokenize

df["tokens"] = df["clean_text"].apply(word_tokenize)
