import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load sample data (replace with pd.read_csv('metadata.csv') for full dataset)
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

# Data cleaning (same as in analysis.py)
df['abstract'] = df['abstract'].fillna('')
df['journal'] = df['journal'].fillna('Unknown')
df['authors'] = df['authors'].fillna('Unknown')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Streamlit app
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Interactive widget
year_range = st.slider("Select year range", min_value=2000, max_value=2022, value=(2019, 2022))

# Filter data by year range
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Display sample data
st.write("Sample data:")
st.dataframe(filtered_df.head())

# Visualization: Publications by year
fig, ax = plt.subplots()
filtered_df['year'].value_counts().sort_index().plot(kind='bar', ax=ax)
ax.set_title('Publications by Year')
ax.set_xlabel('Year')
ax.set_ylabel('Count')
st.pyplot(fig)

# Visualization: Top journals
top_journals_filtered = filtered_df['journal'].value_counts().head(5)
fig2, ax2 = plt.subplots()
top_journals_filtered.plot(kind='bar', ax=ax2)
ax2.set_title('Top Journals')
ax2.set_xlabel('Journal')
ax2.set_ylabel('Count')
st.pyplot(fig2)