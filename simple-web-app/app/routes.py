from flask import render_template
from app import app

@app.route('/')
def home():
    return render_template('base.html')

@app.route('/about')
def about():
    return render_template('about.html')  # Assuming there will be an about.html template in the future.