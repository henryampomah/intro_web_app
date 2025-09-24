from flask import Flask

app = Flask(__name__)
disease = [
    {"Influenza": "Influenza virus"},
    {"Malaria": "Plasmodium parasite"},
    {"Tuberculosis": "Mycobacterium tuberculosis"},
    {"COVID-19": "SARS-CoV-2 virus"},
    {"Cholera": "Vibrio cholerae bacteria"}
]
@app.route('/')
def index():
    return 'Hello world'
@app.route('/health')
def health():
    return disease
@app.route('/whereami')
def about():
    return disease[3]
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')