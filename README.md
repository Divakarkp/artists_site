# One World Artists Agency Website

A modern, responsive website for One World Artists Agency, inspired by the original One World Artists website. This Flask-based application showcases artists, provides booking information, and offers a professional agency presence.

## Features

- **Modern Design**: Clean, professional design with smooth animations and hover effects
- **Responsive Layout**: Fully responsive design that works on all devices
- **Artist Showcase**: Beautiful grid layout displaying artists with images and information
- **Alphabetical Roster**: Organized artist roster page with alphabetical grouping
- **Contact Information**: Multiple contact options for different services
- **About Section**: Company information with statistics and background

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles
- **Fonts**: Google Fonts (Inter)
- **Icons**: CSS-based icons and effects

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd artists_site
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:5000`

## Project Structure

```
artists_site/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── static/               # Static files
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   └── images/           # Artist images
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── roster.html       # Artist roster
│   ├── about.html        # About page
│   └── contact.html      # Contact page
└── data/                 # Data files
    └── artists.json      # Artist data (if using JSON)
```

## Pages

### Home Page (`/`)
- Hero section with agency branding
- Grid display of featured artists
- Artist cards with images, names, genres, and countries

### Roster Page (`/roster`)
- Alphabetically organized artist list
- Clean, card-based layout
- Easy navigation through artist names

### About Page (`/about`)
- Company information and mission
- Statistics showcasing agency reach
- Professional presentation of services

### Contact Page (`/contact`)
- Multiple contact options for different services
- Direct email links for bookings, management, and partnerships
- Professional contact interface

## Customization

### Adding Artists
To add new artists, edit the `artists_data` list in `app.py`:

```python
{
    "name": "Artist Name",
    "image": "artist_image.jpg",
    "genre": "Music Genre",
    "country": "Country"
}
```

### Styling
- Main styles are in `static/css/style.css`
- Uses modern CSS Grid and Flexbox
- Responsive design with mobile-first approach
- Custom animations and hover effects

### Images
- Place artist images in `static/images/`
- Recommended size: 400x400px or larger
- Supported formats: JPG, PNG, WebP

## Development

### Running in Development Mode
```bash
python app.py
```
The application will run in debug mode with auto-reload enabled.

### Production Deployment
For production deployment, consider:
- Using a production WSGI server (Gunicorn, uWSGI)
- Setting up proper environment variables
- Configuring a reverse proxy (Nginx)
- Using a CDN for static assets

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

This project is for educational and demonstration purposes.

## Credits

Inspired by the original [One World Artists Agency](https://www.oneworldartists.agency/) website.
