import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("📊 Creating visualization...")

# Simple dummy data banao (actual IMDb data ke bajay)
data = {
    'Rank': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'],
    'Title': ['Shawshank', 'Godfather', 'Dark Knight', 'Inception', 'Pulp Fiction', 
              'Forrest Gump', 'Matrix', 'Goodfellas', 'Silence of Lambs', 'Parasite'],
    'Year': [1994, 1972, 2008, 2010, 1994, 1994, 1999, 1990, 1991, 2019],
    'Rating': [9.3, 9.2, 9.0, 8.8, 8.9, 8.8, 8.7, 8.7, 8.6, 8.5]
}

df = pd.DataFrame(data)

print(f"✅ Data ready! Total Movies: {len(df)}")
print(f"Average Rating: {df['Rating'].mean():.2f}")

# Create visualizations
sns.set_style("darkgrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1: Rating Distribution
axes[0, 0].hist(df['Rating'], bins=5, color='steelblue', edgecolor='black')
axes[0, 0].set_title('Rating Distribution', fontweight='bold', fontsize=12)
axes[0, 0].set_xlabel('Rating')
axes[0, 0].set_ylabel('Count')

# Chart 2: Top 10 Movies (all of them)
axes[0, 1].barh(range(len(df)), df['Rating'], color='coral')
axes[0, 1].set_yticks(range(len(df)))
axes[0, 1].set_yticklabels(df['Title'], fontsize=9)
axes[0, 1].set_title('Movie Ratings', fontweight='bold', fontsize=12)
axes[0, 1].invert_yaxi