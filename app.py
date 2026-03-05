from flask import Flask, render_template

app = Flask(__name__)

# Artist Data - Add your artists here
# To add a new artist:
# 1. Add their image to static/images/ folder
# 2. Add their data below following the same format
artists_data = [
    {
        "name": "Shobhit",
        "image": "Shobhit.jpg",
        "genre": "DJ",
        "country": "India",
        "biography": "Shobhit is a talented DJ and producer from India, known for his unique style that blends elements of techno, house, and trance. With over 10 years of experience in the electronic music scene, he continues to push boundaries and create unforgettable experiences.",
        "social_media": {
            "instagram": "https://instagram.com/shobhit",
            "spotify": "https://open.spotify.com/artist/shobhit",
            "tiktok": "https://tiktok.com/@shobhit",
            "facebook": "https://facebook.com/shobhit",
            "website": "https://shobhit.com",
            "soundcloud": "https://soundcloud.com/shobhit",
            "youtube": "https://youtube.com/@shobhit"
        }
    },
    {
        "name": "Skywalkerz",
        "image": "Skywalkerz.jpg", 
        "genre": "DJ & Producer",
        "country": "India",
        "biography": "Skywalkerz is a dynamic DJ and producer who has been making waves in the Indian electronic music scene. His innovative approach to music production and energetic performances have earned him recognition across the country.",
        "social_media": {
            "instagram": "https://instagram.com/skywalkerz",
            "spotify": "https://open.spotify.com/artist/skywalkerz",
            "tiktok": "https://tiktok.com/@skywalkerz",
            "facebook": "https://facebook.com/skywalkerz",
            "website": "https://skywalkerz.com",
            "soundcloud": "https://soundcloud.com/skywalkerz",
            "youtube": "https://youtube.com/@skywalkerz"
        }
    },
    {
        "name": "Snezhana Muse",
        "image": "Snezhana Muse.jpg",
        "genre": "House DJ / Producer / Model",
        "country": "Dubai",
        "biography": "Snezhana Muse is a multi-talented artist from Dubai, working as a house DJ, producer, and model. Her unique blend of creativity and technical skill has made her a standout figure in the electronic music industry.",
        "social_media": {
            "instagram": "https://instagram.com/snezhana_muse",
            "spotify": "https://open.spotify.com/artist/snezhana_muse",
            "tiktok": "https://tiktok.com/@snezhana_muse",
            "facebook": "https://facebook.com/snezhana_muse",
            "website": "https://snezhana_muse.com",
            "soundcloud": "https://soundcloud.com/snezhana_muse",
            "youtube": "https://youtube.com/@snezhana_muse"
        }
    },
    {
        "name": "Vedant Sharma",
        "image": "Vedant sharma.jpg",
        "genre": "Dxb",
        "country": "Goa",
        "biography": "Vedant Sharma is a Goa-based DJ and producer specializing in Dxb music. His deep understanding of the genre and connection with the local music scene has made him a respected figure in the electronic music community.",
        "social_media": {
            "instagram": "https://instagram.com/vedant_sharma",
            "spotify": "https://open.spotify.com/artist/vedant_sharma",
            "tiktok": "https://tiktok.com/@vedant_sharma",
            "facebook": "https://facebook.com/vedant_sharma",
            "website": "https://vedant_sharma.com",
            "soundcloud": "https://soundcloud.com/vedant_sharma",
            "youtube": "https://youtube.com/@vedant_sharma"
        }
    },
    {
        "name": "Zeeqar Lakhani",
        "image": "Zeeqar Lakhani.jpg",
        "genre": "Music Producer",
        "country": "India",
        "biography": "Zeeqar Lakhani is a skilled music producer from India who has been crafting electronic music for over a decade. His productions are known for their unique style that seamlessly blends elements of techno, house, and trance.",
        "social_media": {
            "instagram": "https://instagram.com/zeeqar_lakhani",
            "spotify": "https://open.spotify.com/artist/zeeqar_lakhani",
            "tiktok": "https://tiktok.com/@zeeqar_lakhani",
            "facebook": "https://facebook.com/zeeqar_lakhani",
            "website": "https://zeeqar_lakhani.com",
            "soundcloud": "https://soundcloud.com/zeeqar_lakhani",
            "youtube": "https://youtube.com/@zeeqar_lakhani"
        }
    }
    # Add more artists here following the same format:
    # {
    #     "name": "Artist Name",
    #     "image": "artist_image.jpg",
    #     "genre": "Music Genre",
    #     "country": "Country",
    #     "biography": "Artist biography and description...",
    #     "social_media": {
    #         "instagram": "https://instagram.com/artist",
    #         "spotify": "https://open.spotify.com/artist/artist",
    #         "tiktok": "https://tiktok.com/@artist",
    #         "facebook": "https://facebook.com/artist",
    #         "website": "https://artist.com",
    #         "soundcloud": "https://soundcloud.com/artist",
    #         "youtube": "https://youtube.com/@artist"
    #     }
    # },
]

# Function to automatically generate roster data from artists_data
def generate_roster():
    roster = {}
    for artist in artists_data:
        first_letter = artist["name"][0].upper()
        if first_letter not in roster:
            roster[first_letter] = []
        roster[first_letter].append(artist["name"])
    
    # Sort each letter's artists alphabetically
    for letter in roster:
        roster[letter].sort()
    
    return roster

# Generate roster data automatically
artists_roster = generate_roster()

# Home Page
@app.route("/")
def index():
    return render_template("index.html", artists=artists_data)

# Roster Page
@app.route("/roster")
def roster():
    return render_template("roster.html", artists=artists_data)

# About Page
@app.route("/about")
def about():
    return render_template("about.html")

# Contact Page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# Artist Detail Page
@app.route("/artist/<artist_name>")
def artist_detail(artist_name):
    # Convert URL-friendly name back to artist name
    artist_name_clean = artist_name.replace('-', ' ').title()
    
    # Find the artist
    artist = None
    artist_index = 0
    for i, a in enumerate(artists_data):
        if a["name"].lower() == artist_name_clean.lower():
            artist = a
            artist_index = i + 1
            break
    
    if artist:
        return render_template("artist_detail.html", 
                             artist=artist, 
                             all_artists=artists_data,
                             artist_index=artist_index,
                             total_artists=len(artists_data))
    return "Artist not found", 404

if __name__ == "__main__":
    app.run(debug=True)
