from flask import Flask, render_template, request
import requests
from config import NEWS_API_KEY

#create the Flask app
app = Flask(__name__)

#Homepage route
#Home / About / Contact / Pricing
@app.route('/')
def index():
    query = request.args.get('query', 'latest')
    url = f"https://newsapi.org/v2/everything?q={query}&apiKey={NEWS_API_KEY}"
    response = requests.get(url)    
    articles = response.json().get('articles', []) 
    filtered_articles = [article for article in articles if "Yahoo" not in article['source']['name'] and 'removed' not in article['title'].lower()]
    return render_template('index.html', articles=filtered_articles, query=query)
 





if __name__ == "__main__":
    app.run(debug=True)