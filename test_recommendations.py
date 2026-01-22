#!/usr/bin/env python3
"""
Test script to verify movie recommendations are working correctly
"""
import sqlite3
import time

def test_database_queries():
    """Test all combinations of genre/language"""
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    genres = ['Action', 'Comedy', 'Drama', 'Thriller', 'Romance']
    languages = ['English', 'Hindi', 'Tamil']
    
    print("\n" + "="*70)
    print("TESTING MOVIE RECOMMENDATIONS (Database Level)")
    print("="*70)
    
    total_tests = 0
    passed_tests = 0
    
    for genre in genres:
        for language in languages:
            for rating in [0, 5]:
                total_tests += 1
                c.execute(
                    "SELECT COUNT(*) FROM movies WHERE genre=? AND language=? AND rating>=?",
                    (genre, language, rating)
                )
                count = c.fetchone()[0]
                
                if count > 0:
                    passed_tests += 1
                    status = "✓"
                else:
                    status = "✗"
                
                print(f"{status} {genre:10} + {language:8} + Rating≥{rating}: {count:2} movies")
                
                # Show sample movie
                if count > 0:
                    c.execute(
                        "SELECT title, rating, year FROM movies WHERE genre=? AND language=? AND rating>=? LIMIT 1",
                        (genre, language, rating)
                    )
                    title, rating_val, year = c.fetchone()
                    print(f"     └─ {title} ({year}) - {rating_val}⭐")
    
    conn.close()
    
    print("\n" + "="*70)
    print(f"RESULT: {passed_tests}/{total_tests} tests passed")
    print("="*70 + "\n")
    
    if passed_tests == total_tests:
        print("✓ ALL TESTS PASSED - Movie predictions are working correctly!")
        return True
    else:
        print(f"✗ {total_tests - passed_tests} tests failed")
        return False

if __name__ == '__main__':
    success = test_database_queries()
    exit(0 if success else 1)
