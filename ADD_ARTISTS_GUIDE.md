# How to Add New Artists

## Quick Guide to Add Artists

### Step 1: Add Artist Image
1. Place the artist's image in the `static/images/` folder
2. Use a descriptive filename (e.g., `artist_name.jpg`)
3. Recommended image size: 400x400px or larger
4. Supported formats: JPG, PNG, WebP

### Step 2: Add Artist Data
1. Open `app.py`
2. Find the `artists_data` list
3. Add a new entry following this format:

```python
{
    "name": "Artist Name",
    "image": "artist_image.jpg",
    "genre": "Music Genre",
    "country": "Country",
    "biography": "Artist biography and description..."
},
```

### Example:
```python
{
    "name": "John Newman",
    "image": "john_newman.jpg",
    "genre": "House",
    "country": "UK",
    "biography": "John Newman is a multi-faceted DJ, singer, songwriter and producer. His 2012 hit 'Feel The Love' with Rudimental reached #1 in the Official UK Charts. His debut solo single 'Love Me Again' from his album 'Tribute' charted in the Top 10 in over 30 countries and has amassed over 1.6 billion worldwide streams."
},
```

### Step 3: Restart the Application
1. Stop the current Flask app (Ctrl+C)
2. Run `python app.py` again
3. The new artist will automatically appear on all pages

## What Happens Automatically:
- ✅ Artist appears on the home page grid
- ✅ Artist appears in the roster page (alphabetically sorted)
- ✅ Artist gets their own detail page
- ✅ All navigation and links work automatically
- ✅ Artist is included in the sidebar navigation on detail pages

## Tips:
- Keep image filenames simple and descriptive
- Use consistent naming for the image file and artist name
- Write engaging biographies that highlight the artist's achievements
- The roster will automatically organize artists alphabetically
- All pages will update automatically when you add new artists

## Current Artists:
1. Agents of Time (Techno, Italy)
2. Ajna (Progressive House, Belgium)
3. Amber Broos (House, Belgium)
4. Anna (Techno, Germany)
