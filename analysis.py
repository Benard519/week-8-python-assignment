import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv("metadata.csv")

# Data cleaning
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Analysis: Publications per year
year_counts = df['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.show()

# Analysis: Top journals
top_journals = df['journal'].value_counts().head(10)
top_journals.plot(kind="bar")
plt.title("Top Publishing Journals")
plt.show()

# Analysis: Word cloud of titles
titles = " ".join(df['title'].dropna().tolist())
wc = WordCloud(width=800, height=400, background_color="white").generate(titles)
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.show()
