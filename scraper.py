import requests
from bs4 import BeautifulSoup
import pandas as pd

print("🔄 Data nikaal rahe hain...")

url = "https://www.imdb.com/chart/top250/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

movies = []
count = 0

for row in soup.find_all('tr')[1:51]:
    try:
        cols = row.find_all('td')
        rank = cols[0].text.strip()
        title = cols[1].find('a').text.strip()
        year = cols[1].find('span').text.strip()
        rating = cols[2].text.strip()
        
        movies.append({
            'Rank': rank,
            'Title': title,
            'Year': year,
            'Rating': rating
        })
        count += 1
    except:
        continue

df = pd.DataFrame(movies)
df.to_csv('movies_data.csv', index=False)

print(f"✅ Done! {count} movies save ho gaye!")
print("\nPehle 5 movies:")
print(df.head())