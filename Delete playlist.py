from main import *

playlists = yt.get_library_playlists()
for playlist in playlists:
    title = playlist['title']
    if title == f"Billboard top 100 on {date}":
        playlistId = playlist['playlistId']
        yt.delete_playlist(playlistId)