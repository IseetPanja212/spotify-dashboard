"""Add an album cover link to every song, using the Spotify Web API.

Usage: python add_album_covers.py songs.csv songs_with_covers.csv
Set SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET first. Both come from your app at developer.spotify.com.
"""
import sys

import pandas as pd
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from tqdm import tqdm


def cover_url(sp, album, artist):
    """Return the largest cover for the best match, or None if nothing matches."""
    parts = [f"{field}:{value}" for field, value in (("album", album), ("artist", artist)) if pd.notna(value)]
    if not parts:
        return None
    try:
        found = sp.search(q=" ".join(parts), type="album", limit=1)["albums"]["items"]
    except spotipy.SpotifyException as error:
        print(f"Skipped {album} by {artist}: {error}")
        return None
    return found[0]["images"][0]["url"] if found and found[0]["images"] else None


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials())  # reads the two environment variables
    songs = pd.read_csv(sys.argv[1], encoding="ISO-8859-1")
    tqdm.pandas(desc="Finding covers")
    songs["Album_Cover_URL"] = songs.progress_apply(lambda s: cover_url(sp, s["Album Name"], s["Artist"]), axis=1)
    songs.to_csv(sys.argv[2], index=False)
    print(f"Found {songs['Album_Cover_URL'].notna().sum()} of {len(songs)} covers. Saved to {sys.argv[2]}")


if __name__ == "__main__":
    main()
