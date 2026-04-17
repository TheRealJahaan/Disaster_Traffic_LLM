import folium
import random
from folium import IFrame

# ---------------- Chennai Zones ----------------
ZONES = {
    "Zone-A": (13.0878, 80.2102),  # Anna Nagar
    "Zone-B": (13.0418, 80.2337),  # T Nagar
    "Zone-C": (13.0067, 80.2575)   # Adyar
}

# ---------------- Disaster Locations ----------------
DISASTERS = {
    "Flood": (12.9756, 80.2200),        # Velachery
    "Earthquake": (12.9249, 80.1000),   # Tambaram
    "Cyclone": (13.0475, 80.2824)       # Marina Beach
}

# ---------------- Severity Styling ----------------
SEVERITY_STYLE = {
    "Low": {"radius": 12, "color": "yellow", "opacity": 0.5},
    "Medium": {"radius": 18, "color": "orange", "opacity": 0.7},
    "High": {"radius": 25, "color": "red", "opacity": 0.9}
}

# ---------------- Road-based Detailed Routes ----------------
ROAD_ROUTES = {
    ("Zone-A", "Flood"): [
        (13.0878,80.2102),(13.0850,80.2120),(13.0800,80.2160),
        (13.0720,80.2190),(13.0600,80.2200),(13.0450,80.2203),
        (13.0300,80.2202),(13.0150,80.2201),(13.0000,80.2201),
        (12.9900,80.2201),(12.9756,80.2200)
    ],
    ("Zone-B", "Flood"): [
        (13.0418,80.2337),(13.0350,80.2290),(13.0280,80.2258),
        (13.0200,80.2240),(13.0100,80.2218),(12.9950,80.2206),
        (12.9850,80.2202),(12.9756,80.2200)
    ],
    ("Zone-C", "Flood"): [
        (13.0067,80.2575),(13.0020,80.2518),(12.9950,80.2440),
        (12.9880,80.2360),(12.9820,80.2290),(12.9770,80.2230),
        (12.9756,80.2200)
    ],
    ("Zone-A", "Cyclone"): [
        (13.0878,80.2102),(13.0900,80.2200),(13.0930,80.2320),
        (13.0920,80.2450),(13.0870,80.2580),(13.0760,80.2700),
        (13.0600,80.2780),(13.0475,80.2824)
    ],
    ("Zone-B", "Cyclone"): [
        (13.0418,80.2337),(13.0440,80.2455),(13.0460,80.2580),
        (13.0470,80.2700),(13.0475,80.2824)
    ],
    ("Zone-C", "Cyclone"): [
        (13.0067,80.2575),(13.0140,80.2640),(13.0230,80.2705),
        (13.0350,80.2765),(13.0475,80.2824)
    ],
    ("Zone-A", "Earthquake"): [
        (13.0878,80.2102),(13.0750,80.2020),(13.0600,80.1900),
        (13.0300,80.1650),(12.9800,80.1350),(12.9249,80.1000)
    ],
    ("Zone-B", "Earthquake"): [
        (13.0418,80.2337),(13.0200,80.2100),(12.9900,80.1700),
        (12.9600,80.1300),(12.9249,80.1000)
    ],
    ("Zone-C", "Earthquake"): [
        (13.0067,80.2575),(12.9850,80.2200),(12.9600,80.1700),
        (12.9400,80.1300),(12.9249,80.1000)
    ]
}

# ---------------- Map Generator ----------------
def create_disaster_map(disaster_type, start_zone, severity):

    m = folium.Map(location=[13.0827, 80.2707], zoom_start=11)

    # Zones
    for zone, coord in ZONES.items():
        folium.Marker(
            coord,
            popup=zone,
            icon=folium.Icon(color="blue", icon="info-sign")
        ).add_to(m)

    # Affected area
    style = SEVERITY_STYLE[severity]
    disaster_coord = DISASTERS[disaster_type]

    folium.CircleMarker(
        disaster_coord,
        radius=style["radius"],
        color=style["color"],
        fill=True,
        fill_color=style["color"],
        fill_opacity=style["opacity"],
        popup=f"<b>{disaster_type}</b><br>Severity: <b>{severity}</b>"
    ).add_to(m)

    # Emergency route
    route = ROAD_ROUTES[(start_zone, disaster_type)]
    folium.PolyLine(
        route,
        color="green",
        weight=7,
        tooltip="🚑 Shortest Emergency Road Route"
    ).add_to(m)

    # Traffic signals
    for i, pt in enumerate(route[2::3]):
        t = random.randint(30, 90)
        html = f"""
        <b>🚦 Signal {i+1}</b><br>
        Time Left: <span id="s{i}">{t}</span>s
        <script>
        var x{i}={t};
        setInterval(function(){{
            if(x{i}>0){{
                x{i}--;
                document.getElementById("s{i}").innerHTML=x{i};
            }}
        }},1000);
        </script>
        """
        folium.Marker(
            pt,
            popup=folium.Popup(IFrame(html, 220, 110)),
            icon=folium.Icon(color="orange", icon="pause")
        ).add_to(m)

    return m
