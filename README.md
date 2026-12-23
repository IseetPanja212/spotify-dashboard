# Spotify streaming dashboard

A one-page Power BI dashboard about 4,307 popular songs on Spotify, with 1.9 trillion streams between them. It shows how songs compare, when they were released and how often people looked them up on Shazam.

![The Spotify dashboard](images/dashboard.png)

## What you can do

- **Filter by artist, track or release year.** Every figure on the page updates.
- **Look up a song** to see its artist, release date, popularity, streams, playlist reach and Shazam searches.
- **Look at the timing:** streams by the year, month and weekday a song came out.

One thing it shows: songs released on a Friday have just over half of all the streams.

## Open it

1. Download [`Spotify_Dashboard.pbix`](Spotify_Dashboard.pbix).
2. Open it in [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop), which is free and runs on Windows.

The data is saved inside the file.

## How it was made

- **The data** is the Most Streamed Spotify Songs 2024 dataset from Kaggle.
- **Python** and the Spotify Web API added the album covers. The script is [`add_album_covers.py`](add_album_covers.py).
- **DAX** measures work out the totals and the highest scoring track.
- **Power BI** puts it on one page with linked filters.

The charts by month and weekday use each song's release date. They don't show when people listened.

This is a personal project. It isn't connected to Spotify.
