from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

# Database file path
DATABASE = 'database.db'

# Initialize database and insert sample movies
def init_db():
    """Create database and tables if they don't exist, then insert sample movies"""
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Create movies table with year column
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                language TEXT NOT NULL,
                rating REAL NOT NULL,
                year INTEGER NOT NULL
            )
        ''')
        
        # Insert sample movies (70+ movies from 2000 onwards with complete genre/language coverage)
        sample_movies = [
            # ========== ENGLISH ACTION MOVIES ==========
            ('Avengers: Endgame', 'Action', 'English', 8.4, 2019),
            ('The Dark Knight Rises', 'Action', 'English', 8.5, 2012),
            ('Mad Max: Fury Road', 'Action', 'English', 8.1, 2015),
            ('John Wick', 'Action', 'English', 8.1, 2014),
            ('Mission Impossible', 'Action', 'English', 7.1, 2018),
            ('Fast & Furious 7', 'Action', 'English', 7.1, 2015),
            
            # ========== ENGLISH COMEDY MOVIES ==========
            ('The Grand Budapest Hotel', 'Comedy', 'English', 8.1, 2014),
            ('Superbad', 'Comedy', 'English', 7.6, 2007),
            ('Dumb and Dumber', 'Comedy', 'English', 7.3, 1994),
            ('The Hangover', 'Comedy', 'English', 7.7, 2009),
            ('Bridesmaids', 'Comedy', 'English', 7.3, 2011),
            ('Tropic Thunder', 'Comedy', 'English', 7.0, 2008),
            
            # ========== ENGLISH DRAMA MOVIES ==========
            ('The Shawshank Redemption', 'Drama', 'English', 9.3, 1994),
            ('Forrest Gump', 'Drama', 'English', 8.8, 1994),
            ('Good Will Hunting', 'Drama', 'English', 8.3, 1997),
            ('The Pursuit of Happyness', 'Drama', 'English', 8.2, 2006),
            ('Life is Beautiful', 'Drama', 'English', 8.6, 1997),
            ('Moonlight', 'Drama', 'English', 7.4, 2016),
            
            # ========== ENGLISH THRILLER MOVIES ==========
            ('The Dark Knight', 'Thriller', 'English', 9.0, 2008),
            ('Inception', 'Thriller', 'English', 8.8, 2010),
            ('Parasite', 'Thriller', 'English', 8.6, 2019),
            ('Se7en', 'Thriller', 'English', 8.6, 1995),
            ('Zodiac', 'Thriller', 'English', 7.3, 2007),
            ('Primal Fear', 'Thriller', 'English', 7.3, 1996),
            
            # ========== ENGLISH ROMANCE MOVIES ==========
            ('Titanic', 'Romance', 'English', 7.8, 1997),
            ('The Notebook', 'Romance', 'English', 7.8, 2004),
            ('La La Land', 'Romance', 'English', 8.0, 2016),
            ('Pride and Prejudice', 'Romance', 'English', 7.8, 2005),
            ('Eternal Sunshine', 'Romance', 'English', 8.3, 2004),
            
            # ========== HINDI ACTION MOVIES ==========
            ('Jawan', 'Action', 'Hindi', 6.9, 2023),
            ('War', 'Action', 'Hindi', 7.4, 2019),
            ('Fighter', 'Action', 'Hindi', 7.3, 2024),
            ('Khiladi', 'Action', 'Hindi', 6.7, 2023),
            ('Bade Miyan Chote Miyan', 'Action', 'Hindi', 7.1, 2024),
            
            # ========== HINDI COMEDY MOVIES ==========
            ('Hera Pheri', 'Comedy', 'Hindi', 7.2, 2000),
            ('Andaz Apna Apna', 'Comedy', 'Hindi', 7.8, 1994),
            ('Dhamaal', 'Comedy', 'Hindi', 7.5, 2007),
            ('Jaane Bhi Do Yaaron', 'Comedy', 'Hindi', 7.7, 1986),
            
            # ========== HINDI DRAMA MOVIES ==========
            ('Jolly LLB', 'Drama', 'Hindi', 7.5, 2013),
            ('Dangal', 'Drama', 'Hindi', 8.4, 2016),
            ('3 Idiots', 'Drama', 'Hindi', 8.4, 2009),
            ('Pink', 'Drama', 'Hindi', 7.8, 2016),
            ('Lagaan', 'Drama', 'Hindi', 8.1, 2001),
            ('Swadesh', 'Drama', 'Hindi', 7.2, 2004),
            
            # ========== HINDI THRILLER MOVIES ==========
            ('Drishyam', 'Thriller', 'Hindi', 8.5, 2015),
            ('Article 15', 'Thriller', 'Hindi', 8.1, 2019),
            ('Khiladi 1080', 'Thriller', 'Hindi', 6.7, 2015),
            ('Ittefaq', 'Thriller', 'Hindi', 7.1, 2017),
            
            # ========== HINDI ROMANCE MOVIES ==========
            ('Dilwale Dulhania Le Jayenge', 'Romance', 'Hindi', 8.0, 1995),
            ('Kabhi Khushi Kabhie Gham', 'Romance', 'Hindi', 7.4, 2001),
            ('Aditya 369', 'Romance', 'Hindi', 7.6, 2009),
            ('Veer Zaara', 'Romance', 'Hindi', 7.4, 2004),
            
            # ========== TAMIL ACTION MOVIES ==========
            ('Jailer', 'Action', 'Tamil', 7.2, 2023),
            ('Kabali', 'Action', 'Tamil', 6.8, 2016),
            ('Mersal', 'Action', 'Tamil', 6.3, 2017),
            ('Pushpa', 'Action', 'Tamil', 6.9, 2021),
            ('Master', 'Action', 'Tamil', 7.3, 2021),
            ('Soorarai Pottru', 'Action', 'Tamil', 8.2, 2020),
            
            # ========== TAMIL COMEDY MOVIES ==========
            ('Imaikkaa Nodigal', 'Comedy', 'Tamil', 6.5, 2018),
            ('Velaiyilla Pattathari', 'Comedy', 'Tamil', 6.8, 2014),
            ('Padayottam', 'Comedy', 'Tamil', 7.1, 2012),
            ('Aayirathil Oruvan', 'Comedy', 'Tamil', 6.9, 2009),
            
            # ========== TAMIL DRAMA MOVIES ==========
            ('Asuran', 'Drama', 'Tamil', 7.9, 2019),
            ('Karnan', 'Drama', 'Tamil', 7.8, 2021),
            ('Pisaasu', 'Drama', 'Tamil', 6.8, 2014),
            ('Peranbu', 'Drama', 'Tamil', 7.6, 2018),
            
            # ========== TAMIL THRILLER MOVIES ==========
            ('Kaavalan', 'Thriller', 'Tamil', 6.9, 2011),
            ('Siddharth', 'Thriller', 'Tamil', 7.5, 2013),
            
            # ========== TAMIL ROMANCE MOVIES ==========
            ('Vadacurry', 'Romance', 'Tamil', 6.4, 2015),
            ('Oh My Kadavule', 'Romance', 'Tamil', 7.3, 2020),
            ('Nerunchi Vaa', 'Romance', 'Tamil', 6.7, 2014),
        ]
        
        cursor.executemany(
            'INSERT INTO movies (title, genre, language, rating, year) VALUES (?, ?, ?, ?, ?)',
            sample_movies
        )
        
        conn.commit()
        conn.close()
        print("✓ Database initialized with sample movies!")

# Initialize database when app starts
init_db()

# Function to get recommendations based on user preferences
def get_recommendations(genre, language, min_rating):
    """
    Query database to get movies matching user preferences
    
    Args:
        genre (str): Selected movie genre
        language (str): Selected movie language
        min_rating (float): Minimum rating threshold
    
    Returns:
        list: List of dictionaries containing movie information
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    cursor = conn.cursor()
    
    # SQL query to filter movies based on preferences
    query = '''
        SELECT id, title, genre, language, rating, year 
        FROM movies 
        WHERE genre = ? AND language = ? AND rating >= ?
        ORDER BY rating DESC
    '''
    
    cursor.execute(query, (genre, language, min_rating))
    movies = cursor.fetchall()
    conn.close()
    
    return [dict(movie) for movie in movies]

# Route: Home page - display preference form
@app.route('/', methods=['GET'])
def index():
    """Display the home page with movie preference form"""
    return render_template('index.html')

# Route: Process form submission and show recommendations
@app.route('/recommend', methods=['POST'])
def recommend():
    """
    Process user preferences and return recommended movies
    
    Form data expected:
        - genre: Selected genre
        - language: Selected language
        - rating: Minimum rating value
    """
    # Get form data from user submission
    genre = request.form.get('genre', '').strip()
    language = request.form.get('language', '').strip()
    
    try:
        min_rating = float(request.form.get('rating', 0))
    except ValueError:
        min_rating = 0
    
    # Validate that all fields are selected
    if not genre or not language:
        return render_template('recommendations.html', 
                             movies=[], 
                             message="Please select both genre and language!",
                             error=True)
    
    # Get recommendations from database
    print(f"\n{'='*60}")
    print(f"RECOMMENDATION REQUEST:")
    print(f"  Genre: {genre}")
    print(f"  Language: {language}")
    print(f"  Min Rating: {min_rating}")
    print(f"{'='*60}")
    
    movies = get_recommendations(genre, language, min_rating)
    print(f"✓ Found {len(movies)} movies\n")
    
    # Prepare response message
    if movies:
        message = f"Found {len(movies)} movie(s) matching your preferences!"
    else:
        message = "Sorry, no movies found matching your preferences. Try different criteria!"
    
    return render_template('recommendations.html', 
                         movies=movies, 
                         message=message,
                         genre=genre,
                         language=language,
                         rating=min_rating)

# Error handling for 404
@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors gracefully"""
    return "Page not found!", 404

# Error handling for 500
@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors gracefully"""
    return "An internal error occurred!", 500

if __name__ == '__main__':
    # Run Flask app in debug mode
    app.run(debug=True, port=5000)
