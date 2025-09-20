import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

# Part 1: Data Loading and Basic Exploration

# Sample data simulating CORD-19 metadata.csv (since full dataset is large)
columns = [
    'cord_uid', 'sha', 'source_x', 'title', 'doi', 'pmcid', 'pubmed_id', 'license',
    'abstract', 'publish_time', 'authors', 'journal', 'url'
]
data = [
    ['ug7v899j', 'd1aafb70c066a2068b02786f8929fd9c900897fb', 'PMC', 'Clinical features of culture-proven Mycoplasma pneumoniae infections at King Abdulaziz University Hospital, Jeddah, Saudi Arabia', '10.1186/1471-2334-1-6', None, None, None, 'OBJECTIVE: This study was conducted to identify the clinical features...', '2001-07-04', 'Madani, Tariq A; Al-Ghamdi, Aisha A', 'BMC Infect Dis', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC35282/'],
    ['abc12345', 'sha2', 'PMC', 'Study on COVID-19 Transmission', 'doi2', None, None, None, 'Abstract about transmission...', '2019-12-01', 'Author1; Author2', 'Journal A', 'url2'],
    ['def67890', 'sha3', 'MedRxiv', 'Vaccine Development for SARS-CoV-2', 'doi3', None, None, None, 'Abstract on vaccines...', '2020-03-15', 'Author3', 'Journal B', 'url3'],
    ['ghi11223', 'sha4', 'PMC', 'Impact of Lockdowns on Economy', 'doi4', None, None, None, 'Economic impact abstract...', '2020-05-20', 'Author4; Author5', 'Journal C', 'url4'],
    ['jkl44556', 'sha5', 'BioRxiv', 'Genomic Analysis of COVID-19', 'doi5', None, None, None, 'Genomics abstract...', '2020-07-10', 'Author6', 'Journal A', 'url5'],
    ['mno77889', 'sha6', 'PMC', 'Mental Health During Pandemic', 'doi6', None, None, None, 'Mental health abstract...', '2021-01-05', 'Author7; Author8', 'Journal D', 'url6'],
    ['pqr00112', 'sha7', 'MedRxiv', 'Treatment Options for COVID-19', 'doi7', None, None, None, 'Treatments abstract...', '2021-04-12', 'Author9', 'Journal B', 'url7'],
    ['stu33445', 'sha8', 'PMC', 'Long-term Effects of COVID-19', 'doi8', None, None, None, 'Long COVID abstract...', '2021-08-25', 'Author10; Author11', 'Journal E', 'url8'],
    ['vwx66778', 'sha9', 'BioRxiv', 'Variants of Concern in SARS-CoV-2', 'doi9', None, None, None, 'Variants abstract...', '2022-02-14', 'Author12', 'Journal C', 'url9'],
    ['yz012345', 'sha10', 'PMC', 'Public Health Response to Pandemic', 'doi10', None, None, None, 'Public health abstract...', '2022-06-30', 'Author13; Author14', 'Journal A', 'url10']
]

df = pd.DataFrame(data, columns=columns)

# Examine first few rows
print("First few rows:")
print(df.head())

# Dimensions
print("\nShape:", df.shape)

# Data types
print("\nInfo:")
df.info()

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Basic statistics
print("\nDescribe:")
print(df.describe())

# Part 2: Data Cleaning and Preparation

# Handle missing values
df['abstract'] = df['abstract'].fillna('')
df['journal'] = df['journal'].fillna('Unknown')
df['authors'] = df['authors'].fillna('Unknown')

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Create abstract word count
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

print("\nAfter cleaning:")
print(df.head())

# Part 3: Data Analysis and Visualization

# Count papers by publication year
year_counts = df['year'].value_counts().sort_index()
print("\nPapers by year:")
print(year_counts)

# Top journals
top_journals = df['journal'].value_counts().head(5)
print("\nTop journals:")
print(top_journals)

# Most frequent words in titles
titles_text = ' '.join(df['title'].dropna().tolist()).lower()
words = titles_text.split()
word_freq = Counter(words).most_common(20)
print("\nTop words in titles:")
print(word_freq)

# Visualizations

# Publications over time
plt.figure(figsize=(10, 5))
year_counts.plot(kind='bar')
plt.title('Number of Publications by Year')
plt.xlabel('Year')
plt.ylabel('Count')
plt.savefig('publications_by_year.png')
plt.close()

# Top journals
plt.figure(figsize=(10, 5))
top_journals.plot(kind='bar')
plt.title('Top Journals Publishing COVID-19 Research')
plt.xlabel('Journal')
plt.ylabel('Count')
plt.savefig('top_journals.png')
plt.close()

# Word frequency bar
words, counts = zip(*word_freq)
plt.figure(figsize=(12, 6))
plt.bar(words, counts)
plt.title('Top Words in Titles')
plt.xticks(rotation=45)
plt.savefig('top_words.png')
plt.close()

# Distribution by source
source_counts = df['source_x'].value_counts()
plt.figure(figsize=(8, 4))
source_counts.plot(kind='bar')
plt.title('Paper Counts by Source')
plt.savefig('sources.png')
plt.close()