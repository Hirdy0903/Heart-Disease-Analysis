from flask import Flask, render_template
from data_analysis import analyze_heart_disease_data
import os

app = Flask(__name__)

@app.route('/')
def home():
    # Run analysis to fetch quick statistics
    csv_path = 'Heart_new2.csv'
    
    # Analyze the data (or cache it in a real app)
    stats = analyze_heart_disease_data(csv_path)
    
    # If file not found, inject some defaults
    if not stats:
        stats = {
            'total_records': 0,
            'hd_cases': 0,
            'high_bmi_hd': 0,
            'smoking_hd': 0
        }
        
    return render_template('index.html', stats=stats)

if __name__ == '__main__':
    # Run the Flask app on localhost:5000
    app.run(debug=True, port=5000)
