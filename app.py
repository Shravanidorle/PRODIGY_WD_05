import os
from flask import Flask, render_template, request
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
API_KEY = os.getenv("WEATHER_API_KEY")

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    if request.method == 'POST':
        city = request.form.get('city')
       
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        
        try:
            response = requests.get(url)
            if response.status_code == 200:
                weather_data = response.json()
        except Exception as e:
            print(f"Error: {e}")
            
    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)