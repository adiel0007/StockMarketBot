import streamlit as st
import streamlit.components.v1 as components

# הגדרת הדף לרוחב מלא
st.set_page_config(page_title="AlphaForge AI", layout="wide")

# פונקציה לטעינת והצגת ה-HTML
def load_html_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # הצגת ה-HTML בתוך iframe
    # גובה: הגדרתי 1200 פיקסלים כדי להכיל את כל הדאשבורד
    # scrolling: מאפשר גלילה בתוך ה-iframe אם הדף ארוך
    components.html(html_content, height=1200, scrolling=True)

# הרצת הפונקציה
load_html_file("index.html")