import pandas as pd
import numpy as np

# Učitavanje podataka
df_alltime = pd.read_csv('spotify/spotify_alltime_top100_songs.csv')
df_artists = pd.read_csv('spotify/spotify_wrapped_2025_top50_artists.csv')
df_songs = pd.read_csv('spotify/spotify_wrapped_2025_top50_songs.csv')

print("=" * 80)
print("OSNOVNI PREGLED SVIH DATAFRAME-OVA")
print("=" * 80)

# ============================================================================
# ZA SVE DATAFRAME-OVE: OSNOVNI PREGLED
# ============================================================================

print("\n--- SPOTIFY ALL-TIME TOP 100 SONGS ---")
print("\n1. Prvih 5 redova:")
print(df_alltime.head())

print("\n2. Nazivi kolona:")
print(df_alltime.columns.tolist())

print("\n3. Provera praznih ćelija:")
print(df_alltime.isnull().sum())

print("\n4. Tipovi podataka:")
print(df_alltime.dtypes)

print("\n" + "=" * 80)
print("\n--- SPOTIFY WRAPPED 2025 TOP 50 ARTISTS ---")
print("\n1. Prvih 5 redova:")
print(df_artists.head())

print("\n2. Nazivi kolona:")
print(df_artists.columns.tolist())

print("\n3. Provera praznih ćelija:")
print(df_artists.isnull().sum())

print("\n4. Tipovi podataka:")
print(df_artists.dtypes)

print("\n" + "=" * 80)
print("\n--- SPOTIFY WRAPPED 2025 TOP 50 SONGS ---")
print("\n1. Prvih 5 redova:")
print(df_songs.head())

print("\n2. Nazivi kolona:")
print(df_songs.columns.tolist())

print("\n3. Provera praznih ćelija:")
print(df_songs.isnull().sum())

print("\n4. Tipovi podataka:")
print(df_songs.dtypes)

# ============================================================================
# SPOTIFY WRAPPED 2025 TOP 50 ARTISTS
# ============================================================================

print("\n" + "=" * 80)
print("SPOTIFY WRAPPED 2025 TOP 50 ARTISTS - ANALIZA")
print("=" * 80)

print("\n1. Filtrirani Pop izvođači:")
pop_artists = df_artists[df_artists['primary_genre'].str.contains('Pop', case=False, na=False)]
print(pop_artists[['artist_name', 'primary_genre', 'country']])

print("\n2. Prebrojavanje žanrova:")
genre_counts = df_artists['primary_genre'].value_counts()
print(genre_counts)

print("\n3. Top 5 država po broju izvođača:")
country_counts = df_artists['country'].value_counts().head(5)
print(country_counts)

print("\n4. Sortiranje prema broju Grammy nagrada:")
sorted_by_grammy = df_artists.sort_values('grammy_wins', ascending=False)
print(sorted_by_grammy[['artist_name', 'grammy_wins', 'primary_genre']])

print("\n5. Izvođači ispod 20 miliona pratilaca:")
below_20m = df_artists[df_artists['followers_millions'] < 20]
print(below_20m[['artist_name', 'followers_millions']])

print("\n6. Grupisanje prema gender atributu:")
gender_groups = df_artists.groupby('gender').size()
print(gender_groups)

print("\n7. Prosek osvojenih Grammy-a za muške i ženske izvođače:")
gender_grammy_avg = df_artists.groupby('gender')['grammy_wins'].mean()
print(gender_grammy_avg)

# ============================================================================
# SPOTIFY WRAPPED 2025 TOP 50 SONGS
# ============================================================================

print("\n" + "=" * 80)
print("SPOTIFY WRAPPED 2025 TOP 50 SONGS - ANALIZA")
print("=" * 80)

print("\n1. Top 5 izvođača po broju pojavljivanja na listi:")
artist_appearances = df_songs['artist'].value_counts().head(5)
print(artist_appearances)

print("\n2. Sumiranje broja ukupnih strimova za svakog izvođača:")
artist_streams = df_songs.groupby('artist')['streams_2025_billions'].sum().sort_values(ascending=False)
print(artist_streams)

print("\n3. Prosek BPM-a prema žanru (uključujući multi-genre pesme):")
# Razdvajanje multi-genre pesama
all_genres = []
for idx, row in df_songs.iterrows():
    genres = row['primary_genre'].split('/')
    for genre in genres:
        all_genres.append({'genre': genre.strip(), 'bpm': row['bpm']})
genre_bpm_df = pd.DataFrame(all_genres)
genre_bpm_avg = genre_bpm_df.groupby('genre')['bpm'].mean().sort_values(ascending=False)
print(genre_bpm_avg)

print("\n4. Pesme sortirane prema godini objavljivanja:")
sorted_by_year = df_songs.sort_values('release_year')
print(sorted_by_year[['song_title', 'artist', 'release_year']])

print("\n5. Prosek danceability-a prema žanru:")
all_genres_dance = []
for idx, row in df_songs.iterrows():
    genres = row['primary_genre'].split('/')
    for genre in genres:
        all_genres_dance.append({'genre': genre.strip(), 'danceability': row['danceability']})
genre_dance_df = pd.DataFrame(all_genres_dance)
genre_dance_avg = genre_dance_df.groupby('genre')['danceability'].mean().sort_values(ascending=False)
print(genre_dance_avg)

print("\n6. Top 5 pesama sa najvećom vrednosti acousticness:")
top_acoustic = df_songs.nlargest(5, 'acousticness')
print(top_acoustic[['song_title', 'artist', 'acousticness']])

print("\n7. Prebrojavanje pojavljivanja država:")
country_counts_songs = df_songs['artist_country'].value_counts()
print(country_counts_songs)

# ============================================================================
# SPOTIFY ALL-TIME TOP 100 SONGS
# ============================================================================

print("\n" + "=" * 80)
print("SPOTIFY ALL-TIME TOP 100 SONGS - ANALIZA")
print("=" * 80)

print("\n1. Podatke sortirani prema godini objavljivanja:")
sorted_alltime = df_alltime.sort_values('release_year')
print(sorted_alltime[['song_title', 'artist', 'release_year']].head(20))

print("\n2. Prosek acousticness-a prema žanru:")
all_genres_acoustic = []
for idx, row in df_alltime.iterrows():
    genres = row['primary_genre'].split('/')
    for genre in genres:
        all_genres_acoustic.append({'genre': genre.strip(), 'acousticness': row['acousticness']})
genre_acoustic_df = pd.DataFrame(all_genres_acoustic)
genre_acoustic_avg = genre_acoustic_df.groupby('genre')['acousticness'].mean().sort_values(ascending=False)
print(genre_acoustic_avg)

print("\n3. Broj pesama objavljenih u svakoj dekadi:")
df_alltime['decade'] = (df_alltime['release_year'] // 10) * 10
decade_counts = df_alltime['decade'].value_counts().sort_index()
print(decade_counts)

print("\n4. Izvođači Pop Rock žanra:")
pop_rock_artists = df_alltime[df_alltime['primary_genre'].str.contains('Pop Rock', case=False, na=False)]
print(pop_rock_artists[['artist', 'song_title', 'primary_genre']])

print("\n5. Svi izvođači eksplicitnih pesama:")
explicit_artists = df_alltime[df_alltime['explicit'] == True]['artist'].unique()
print(explicit_artists)

print("\n6. Pesme sortirane po BPM-u:")
sorted_by_bpm = df_alltime.sort_values('bpm', ascending=False)
print(sorted_by_bpm[['song_title', 'artist', 'bpm']].head(20))

print("\n7. Izdvojeni dueti:")
duets = df_alltime[df_alltime['artist'].str.contains('&|ft\.|feat\.|,', case=False, na=False)]
print(duets[['song_title', 'artist', 'release_year']])

# ============================================================================
# DODATNO: PROVERA PESAMA IZ 2025 U TOP 100 SVIH VREMENA
# ============================================================================

print("\n" + "=" * 80)
print("DODATNO: PESME IZ 2025 TOP 50 KOJE SE POJAVLJUJU U TOP 100 SVIH VREMENA")
print("=" * 80)

# Pronalaženje pesama koje se pojavljuju u oba seta
songs_2025 = set(df_songs['song_title'].str.lower())
songs_alltime = set(df_alltime['song_title'].str.lower())
common_songs = songs_2025.intersection(songs_alltime)

print(f"\nUkupno {len(common_songs)} pesama se pojavljuje na obe liste:")
for song in sorted(common_songs):
    # Pronalaženje detalja iz oba DataFrame-a
    song_2025 = df_songs[df_songs['song_title'].str.lower() == song]
    song_alltime = df_alltime[df_alltime['song_title'].str.lower() == song]
    
    if not song_2025.empty and not song_alltime.empty:
        print(f"\nPesma: {song_2025.iloc[0]['song_title']}")
        print(f"  - Position 2025: #{song_2025.iloc[0]['wrapped_2025_rank']}")
        print(f"  - Position All-Time: #{song_alltime.iloc[0]['alltime_rank']}")
        print(f"  - Artist: {song_2025.iloc[0]['artist']}")
        print(f"  - 2025 Streams: {song_2025.iloc[0]['streams_2025_billions']}B")
        print(f"  - All-Time Streams: {song_alltime.iloc[0]['total_streams_billions']}B")

print("\n" + "=" * 80)
print("KRAJ ANALIZE")
print("=" * 80)
