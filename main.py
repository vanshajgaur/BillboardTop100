import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

day = input("Enter the day you want to search (1-31): ")
month = input("Enter the month (1-12): ")
year = input("Enter the year (1960-current): ")

DATE = day+"/"+month+"/"+year
URL = f"http://www.umdmusic.com/default.asp?Lang=English&Chart=D&ChDay={day}&ChMonth={month}&ChYear={year}&ChBand=&ChSong="

response = requests.get(URL)

soup = BeautifulSoup(response.text, 'html.parser')

title_list = []
titles = soup.find_all(name='td', style="font-size:10pt;font-family:Arial;padding-left:0.1in")
for title in titles:
    new_title = title.text
    title_list.append(new_title)

title_list_cleaned = []
for data in title_list:
    new_data = " ".join(data.split())
    title_list_cleaned.append(new_data)


print(title_list_cleaned)

yt = YTMusic("browser.json")
num = 1
new_playlist = yt.create_playlist(f"Billboard top 100 on {DATE}",
                                  'Enjoy your time capsule',
                                  privacy_status="PUBLIC")

for name in title_list_cleaned:
    try:
        search_results = yt.search(name, filter="songs", limit=1)
        yt.add_playlist_items(new_playlist, [search_results[0]['videoId']])
        print(f"Added {name} to the Playlist")
        num += 1
    except Exception as e:
        print(f"Error adding {name} to the Playlist: {e}")

# for numb in range(83,101):
#     try:
#         search_results = yt.search(title_list_cleaned[numb], filter="songs", limit=1)
#         yt.add_playlist_items(new_playlist, [search_results[0]['videoId']])
#         print(f"Added {title_list_cleaned[numb]} to the Playlist")
#         num += 1
#     except Exception as e:
#         print(f"Error adding {title_list_cleaned[numb]} to the Playlist: {e}")