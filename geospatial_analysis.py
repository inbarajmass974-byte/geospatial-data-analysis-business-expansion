import pandas as pd
import folium

df = pd.read_csv("sales_locations.csv")

m = folium.Map(location=[39.5, -98.35], zoom_start=4)

for _, row in df.iterrows():
    folium.Marker(
        [row["latitude"], row["longitude"]],
        popup=f'{row["city"]}: ${row["sales"]}'
    ).add_to(m)

m.save("geospatial_map.html")
print("Map saved as geospatial_map.html")
