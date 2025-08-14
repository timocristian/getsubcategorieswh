from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/subcategories', methods=['GET'])
def get_hoists():
    url = request.args.get('url')

    if not url:
        return jsonify({'error': 'Lipsește parametrul "url"'}), 400

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        return jsonify({'error': 'Eroare la accesarea URL-ului', 'details': str(e)}), 500

    soup = BeautifulSoup(response.text, 'html.parser')

    names = soup.find_all('a', class_='pt-3')

    results = []
    for tag in names:
        results.append({
            'name': tag.get_text(strip=True),
            'href': tag.get('href')
        })

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
