import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Učitavanje podataka
df = pd.read_csv('spotify/spotify_alltime_top100_songs.csv')

print("=" * 80)
print("SPOTIFY ALL-TIME TOP 100 SONGS - VIZUALIZACIJA")
print("=" * 80)

# ============================================================================
# 1. TOP 5 NAJSLUŠANIJIH PESAMA - TRI RAZLIČITA PRIKAZA
# ============================================================================

print("\n1. Prikazivanje top 5 najslušanijih pesama...")

top5 = df.nlargest(5, 'total_streams_billions')

# Prikaz 1: Bar Chart
fig1a = px.bar(
    top5,
    x='song_title',
    y='total_streams_billions',
    color='artist',
    title='Top 5 Najslušanijih Pesama - Bar Chart',
    labels={'song_title': 'Pesma', 'total_streams_billions': 'Strimovi (milijarde)'},
    text='total_streams_billions'
)
fig1a.update_traces(texttemplate='%{text:.2f}B', textposition='outside')
fig1a.show()

# Prikaz 2: Pie Chart
fig1b = px.pie(
    top5,
    values='total_streams_billions',
    names='song_title',
    title='Top 5 Najslušanijih Pesama - Pie Chart',
    hover_data=['artist']
)
fig1b.show()

# Prikaz 3: Horizontal Bar Chart
fig1c = px.bar(
    top5.sort_values('total_streams_billions'),
    y='song_title',
    x='total_streams_billions',
    color='total_streams_billions',
    orientation='h',
    title='Top 5 Najslušanijih Pesama - Horizontal Bar Chart',
    labels={'song_title': 'Pesma', 'total_streams_billions': 'Strimovi (milijarde)'},
    text='artist',
    color_continuous_scale='Viridis'
)
fig1c.show()

# ============================================================================
# 2. SCATTER PLOT: DANCEABILITY vs ENERGY
# ============================================================================

print("\n2. Scatter plot: Danceability vs Energy...")

fig2 = px.scatter(
    df,
    x='danceability',
    y='energy',
    size='total_streams_billions',
    color='release_year',
    hover_name='song_title',
    hover_data=['artist', 'total_streams_billions'],
    title='Zavisnost Danceability i Energy<br><sub>Veličina = Broj strimova, Boja = Godina objavljivanja</sub>',
    labels={'danceability': 'Danceability', 'energy': 'Energy', 'release_year': 'Godina'},
    color_continuous_scale='Viridis'
)
fig2.update_layout(height=600)
fig2.show()

# Izračunavanje korelacije
correlation_de = df['danceability'].corr(df['energy'])
print(f"Korelacija između danceability i energy: {correlation_de:.3f}")

# ============================================================================
# 3. HISTOGRAM DISTRIBUCIJE GODINA
# ============================================================================

print("\n3. Histogram distribucije godina...")

# Sa nbins=20
fig3a = px.histogram(
    df,
    x='release_year',
    nbins=20,
    title='Distribucija Godina Objavljivanja (nbins=20)',
    labels={'release_year': 'Godina objavljivanja', 'count': 'Broj pesama'},
    color_discrete_sequence=['#1DB954']
)
fig3a.show()

# Sa nbins=50
fig3b = px.histogram(
    df,
    x='release_year',
    nbins=50,
    title='Distribucija Godina Objavljivanja (nbins=50)',
    labels={'release_year': 'Godina objavljivanja', 'count': 'Broj pesama'},
    color_discrete_sequence=['#1ED760']
)
fig3b.show()

# ============================================================================
# 4. PIE CHART: EXPLICIT ATRIBUT
# ============================================================================

print("\n4. Pie chart za explicit atribut...")

explicit_counts = df['explicit'].value_counts()
fig4 = px.pie(
    values=explicit_counts.values,
    names=['Nije eksplicitna' if not x else 'Eksplicitna' for x in explicit_counts.index],
    title='Udeo Eksplicitnih Pesama u Top 100',
    color_discrete_sequence=['#1DB954', '#FF4444']
)
fig4.update_traces(textposition='inside', textinfo='percent+label')
fig4.show()

# ============================================================================
# 5. LINE CHART: UKUPNI STRIMOVI PO GODINAMA
# ============================================================================

print("\n5. Line chart ukupnih strimova po godinama...")

streams_by_year = df.groupby('release_year')['total_streams_billions'].sum().reset_index()
fig5 = px.line(
    streams_by_year,
    x='release_year',
    y='total_streams_billions',
    title='Ukupni Strimovi po Godinama Objavljivanja',
    labels={'release_year': 'Godina objavljivanja', 'total_streams_billions': 'Ukupni strimovi (milijarde)'},
    markers=True
)
fig5.update_traces(line_color='#1DB954', marker=dict(size=8))
fig5.show()

# ============================================================================
# 6. BOX PLOT: BPM PO ŽANRU
# ============================================================================

print("\n6. Box plot BPM-a po žanru...")

fig6 = px.box(
    df,
    x='primary_genre',
    y='bpm',
    title='Raspon BPM-a po Žanrovima',
    labels={'primary_genre': 'Žanr', 'bpm': 'BPM'},
    color='primary_genre'
)
fig6.update_layout(showlegend=False, xaxis_tickangle=-45, height=600)
fig6.show()

# ============================================================================
# 7. BOX PLOT: BPM ZA TOP 10 NAJSLUŠANIJIH ŽANROVA
# ============================================================================

print("\n7. Box plot BPM-a za top 10 najslušanijih žanrova...")

# Pronalaženje top 10 žanrova po broju pesama
top_genres = df['primary_genre'].value_counts().head(10).index
df_top_genres = df[df['primary_genre'].isin(top_genres)]

fig7 = px.box(
    df_top_genres,
    x='primary_genre',
    y='bpm',
    title='Raspon BPM-a za Top 10 Najslušanijih Žanrova',
    labels={'primary_genre': 'Žanr', 'bpm': 'BPM'},
    color='primary_genre'
)
fig7.update_layout(showlegend=False, xaxis_tickangle=-45, height=600)
fig7.show()

# ============================================================================
# 8. SCATTER PLOT: ACOUSTICNESS vs VALENCE
# ============================================================================

print("\n8. Scatter plot: Acousticness vs Valence...")

fig8 = px.scatter(
    df,
    x='acousticness',
    y='valence',
    size='total_streams_billions',
    color='artist_country',
    hover_name='song_title',
    hover_data=['artist', 'total_streams_billions'],
    title='Zavisnost Acousticness i Valence<br><sub>Boja = Država, Veličina = Broj strimova</sub>',
    labels={'acousticness': 'Acousticness', 'valence': 'Valence', 'artist_country': 'Država'},
    size_max=30
)
fig8.update_layout(height=700)
fig8.show()

# ============================================================================
# 9. HEATMAP: KORELACIJA NUMERIČKIH PODATAKA
# ============================================================================

print("\n9. Heatmap korelacije numeričkih podataka...")

# Izdvajanje numeričkih kolona
numeric_cols = ['total_streams_billions', 'bpm', 'release_year', 'danceability', 
                'energy', 'valence', 'acousticness']
correlation_matrix = df[numeric_cols].corr()

fig9 = px.imshow(
    correlation_matrix,
    text_auto='.2f',
    aspect='auto',
    title='Heatmap Korelacije Numeričkih Atributa',
    labels=dict(color='Korelacija'),
    color_continuous_scale='RdBu_r',
    zmin=-1,
    zmax=1
)
fig9.update_layout(height=600, width=800)
fig9.show()

print("\nNajjače korelacije:")
# Pronalaženje najjačih korelacija (ne računajući dijagonalu)
for i in range(len(correlation_matrix.columns)):
    for j in range(i+1, len(correlation_matrix.columns)):
        corr_value = correlation_matrix.iloc[i, j]
        if abs(corr_value) > 0.5:
            print(f"  {correlation_matrix.columns[i]} <-> {correlation_matrix.columns[j]}: {corr_value:.3f}")

# ============================================================================
# 10. 3D SCATTER PLOT
# ============================================================================

print("\n10. 3D Scatter plot: Energy, Danceability, Valence...")

fig10 = px.scatter_3d(
    df,
    x='energy',
    y='danceability',
    z='valence',
    size='total_streams_billions',
    color='release_year',
    hover_name='song_title',
    hover_data=['artist', 'total_streams_billions'],
    title='3D Scatter Plot: Energy, Danceability i Valence<br><sub>Veličina = Broj strimova, Boja = Godina</sub>',
    labels={'energy': 'Energy', 'danceability': 'Danceability', 'valence': 'Valence', 'release_year': 'Godina'},
    color_continuous_scale='Viridis',
    size_max=20
)
fig10.update_layout(height=700)
fig10.show()

print("\n" + "=" * 80)
print("KRAJ VIZUALIZACIJE")
print("=" * 80)
print("\nSvi grafici su otvoreni u browser-u!")
