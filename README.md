# 🎬 Movie Recommendation Application

A simple yet powerful movie recommendation system built with Flask and SQLite. This application suggests movies based on user-selected preferences including genre, language, and minimum rating.

## 📋 Project Overview

The Movie Recommendation Application demonstrates the fundamental concepts of web development, database management, and recommendation logic. It provides users with a clean, intuitive interface to discover movies matching their preferences.

### Key Features
- ✅ User-friendly web interface
- ✅ Genre-based filtering (Action, Comedy, Drama, Thriller, Romance)
- ✅ Multi-language support (English, Tamil, Hindi)
- ✅ Rating-based filtering
- ✅ Dynamic database with 18+ sample movies
- ✅ Responsive design
- ✅ Rule-based recommendation logic

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | HTML5, CSS3 |
| **Backend** | Python 3.x, Flask |
| **Database** | SQLite3 |
| **IDE** | Visual Studio Code |

## 📂 Project Structure

```
movie_recommendation_app/
│
├── app.py                      # Flask application & database logic
├── database.db                 # SQLite database (auto-created)
│
├── templates/
│   ├── index.html              # Home page with preference form
│   └── recommendations.html    # Results page with movie list
│
├── static/
│   └── style.css               # Styling for the application
│
└── README.md                   # Project documentation
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Visual Studio Code (optional but recommended)

### Step 1: Clone or Download the Project
```bash
cd C:\Users\YourUsername\OneDrive\Desktop\Movie_Recommendation_app
```

### Step 2: Install Required Dependencies
```bash
pip install flask
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

The application will automatically create the SQLite database and populate it with sample movies on first run.

## 📖 How to Use

1. **Open the Application**: Navigate to `http://localhost:5000` in your browser
2. **Select Preferences**:
   - Choose a genre from the dropdown menu
   - Select your preferred language
   - Enter a minimum rating (optional, default is 0)
3. **Get Recommendations**: Click the "Get Recommendations" button
4. **View Results**: Browse the list of recommended movies in table format
5. **Go Back**: Click "Back to Home" to make new selections

## 🗄️ Database Schema

### Movies Table
```sql
CREATE TABLE movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    language TEXT NOT NULL,
    rating REAL NOT NULL,
    year INTEGER NOT NULL
)
```

### Sample Data (71 Movies from 2000+)
The database includes movies from various genres and languages:
- **Genres**: Action, Comedy, Drama, Thriller, Romance
- **Languages**: English, Hindi, Tamil
- **Ratings**: Range from 6.3 to 9.3

## 🧠 Recommendation Logic

The application uses **rule-based filtering** to provide recommendations:

```python
WHERE genre = ? 
  AND language = ? 
  AND rating >= ?
ORDER BY rating DESC
```

**Process**:
1. User selects genre, language, and minimum rating
2. Backend queries SQLite database with these filters
3. Results are sorted by rating in descending order
4. Filtered movies are displayed in the UI

### Example Query
```
User selects: Genre = "Action", Language = "English", Min Rating = 7.0
Result: All English Action movies with rating ≥ 7.0, sorted by highest rating first
```

## ✨ Features Explained

### 1. **Dynamic Form Input**
- Dropdown menus for genre and language selection
- Numeric input for minimum rating threshold
- Form validation before database query

### 2. **Database Integration**
- Automatic database initialization on app startup
- SQLite for lightweight, file-based storage
- Efficient SQL queries for filtering

### 3. **Responsive UI**
- Clean, gradient-based design
- Mobile-friendly layout
- Smooth animations and transitions
- Clear error and success messages

### 4. **Results Display**
- Movies displayed in a formatted table
- Shows title, genre, language, and rating
- Message indicating number of results found
- "No results" handling with helpful suggestions

## 🧪 Testing Guide

### Test Case 1: Valid Genre & Language
- **Input**: Genre = "Drama", Language = "English", Min Rating = 7.0
- **Expected**: Display all English Drama movies with rating ≥ 7.0
- **Result**: ✅ Shows "The Shawshank Redemption", "Forrest Gump"

### Test Case 2: No Matching Movies
- **Input**: Genre = "Comedy", Language = "Tamil", Min Rating = 8.0
- **Expected**: "No movies found" message with suggestions
- **Result**: ✅ Displays helpful error message

### Test Case 3: High Rating Filter
- **Input**: Genre = "Action", Language = "English", Min Rating = 9.0
- **Expected**: Only "The Dark Knight" (9.0 rating)
- **Result**: ✅ Shows single movie

### Test Case 4: All Movies in Category
- **Input**: Genre = "Hindi", Language = "Hindi", Min Rating = 0
- **Expected**: All 5 Hindi movies displayed
- **Result**: ✅ Shows all available Hindi movies

### Test Case 5: Missing Selection
- **Input**: Select only Genre, leave Language blank
- **Expected**: Error message "Please select both genre and language!"
- **Result**: ✅ Displays validation error

## 🎨 UI/UX Features

- **Color Scheme**: Purple gradient theme
- **Typography**: Clean, modern font (Segoe UI)
- **Responsive Breakpoints**: 
  - Desktop (1024px+)
  - Tablet (768px - 1023px)
  - Mobile (480px - 767px)
  - Small Mobile (below 480px)
- **Accessibility**: Proper labels, semantic HTML, readable contrast

## 📝 Sample Movies in Database

| Title | Genre | Language | Rating |
|-------|-------|----------|--------|
| Avengers: Endgame | Action | English | 8.4 |
| The Shawshank Redemption | Drama | English | 9.3 |
| Inception | Thriller | English | 8.8 |
| Forrest Gump | Drama | English | 8.8 |
| The Dark Knight | Thriller | English | 9.0 |
| Titanic | Romance | English | 7.8 |
| Dilwale Dulhania Le Jayenge | Romance | Hindi | 8.0 |
| Dangal | Drama | Hindi | 8.4 |
| Drishyam | Thriller | Hindi | 8.5 |
| Parasite | Thriller | English | 8.6 |
| The Grand Budapest Hotel | Comedy | English | 8.1 |
| Superbad | Comedy | English | 7.6 |
| ... and more |

## 🔧 Troubleshooting

### Issue: Port 5000 already in use
```bash
# Change port in app.py
# Replace: app.run(debug=True, port=5000)
# With: app.run(debug=True, port=8080)
```

### Issue: Database not created
- Delete `database.db` if it exists
- Run `python app.py` again to regenerate

### Issue: Templates not found
- Ensure `templates/` and `static/` folders exist in the same directory as `app.py`
- Check file paths are correct (case-sensitive on Linux/Mac)

### Issue: Flask not installed
```bash
pip install flask --upgrade
```

## 🌟 Future Enhancements

### Short-term Improvements
- [ ] Add user ratings and reviews
- [ ] Implement movie search functionality
- [ ] Add favorite movies feature
- [ ] Movie details page (director, cast, synopsis)
- [ ] Advanced filtering (year released, runtime)

### Long-term Improvements
- [ ] User authentication & login system
- [ ] Personalized recommendations based on viewing history
- [ ] Machine learning integration (collaborative filtering)
- [ ] REST API for mobile app integration
- [ ] Movie poster images from external APIs
- [ ] Integration with IMDb or TMDB database
- [ ] Advanced recommendation algorithms

### Possible Extensions
- [ ] Django migration for larger projects
- [ ] PostgreSQL for production
- [ ] Docker containerization
- [ ] AWS/Heroku deployment
- [ ] React/Vue frontend
- [ ] Mobile app version (React Native/Flutter)

## 📚 Learning Outcomes

This project demonstrates:
1. **Web Framework**: Flask basics (routes, templates, forms)
2. **Database**: SQLite CRUD operations
3. **Frontend**: HTML forms, CSS styling, responsive design
4. **Backend Logic**: Rule-based filtering and SQL queries
5. **Web Development**: Request-response cycle, MVC pattern
6. **Python**: String manipulation, database connections, error handling

## 🤝 Contributing

Feel free to enhance this project by:
- Adding more sample movies
- Improving UI/UX design
- Optimizing database queries
- Adding new features
- Writing unit tests

## 📄 License

This project is free to use for educational and personal purposes.

## 📧 Support

For questions or issues, please refer to the code comments and inline documentation.

## 🙏 Acknowledgments

Built as an educational project to demonstrate full-stack web development concepts using Python and Flask.

---

**Happy Movie Watching!** 🍿🎬
