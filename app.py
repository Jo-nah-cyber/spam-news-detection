from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os

app = Flask(__name__)
CORS(app)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///spam_news.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database Model
class NewsArticle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(500), nullable=False)
    content = db.Column(db.Text, nullable=False)
    url = db.Column(db.String(500))
    is_spam = db.Column(db.Boolean, nullable=False)
    confidence = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'url': self.url,
            'is_spam': self.is_spam,
            'confidence': round(self.confidence * 100, 2) if self.confidence else None,
            'timestamp': self.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        }

# Spam Detection Class
class SpamDetector:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.model = MultinomialNB()
        self.trained = False
        self.load_model()
    
    def preprocess_text(self, text):
        # Convert to lowercase and remove special characters
        text = text.lower()
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        return text
    
    def train_initial_model(self):
        # Sample training data for spam news detection
        spam_samples = [
            "SHOCKING: You won't believe what happened next! Click here now!",
            "Free money! Get rich quick! Limited time offer!",
            "Doctors hate this one weird trick! Click to learn more!",
            "BREAKING: Celebrity scandal revealed! Must see photos!",
            "Miracle cure discovered! Big pharma doesn't want you to know!",
            "This simple trick will change your life forever!",
            "Urgent: Your account has been compromised! Click here immediately!",
            "Congratulations! You've won a million dollars! Claim now!",
            "Secret government conspiracy exposed! Share before it's deleted!",
            "Lose 50 pounds in 2 days with this amazing pill!"
        ]
        
        legitimate_samples = [
            "The government announced new economic policies today.",
            "Scientists publish research findings on climate change.",
            "Local community organizes charity event for hospital.",
            "Stock market shows mixed results in quarterly report.",
            "New technology improves renewable energy efficiency.",
            "Education reform bill passes in parliament.",
            "International summit addresses global trade issues.",
            "Research team discovers potential treatment for disease.",
            "City council approves new infrastructure project.",
            "Sports team wins championship in historic match."
        ]
        
        # Combine and create labels
        X_train = [self.preprocess_text(text) for text in spam_samples + legitimate_samples]
        y_train = [1] * len(spam_samples) + [0] * len(legitimate_samples)
        
        # Train the model
        X_vectorized = self.vectorizer.fit_transform(X_train)
        self.model.fit(X_vectorized, y_train)
        self.trained = True
        self.save_model()
    
    def predict(self, text):
        if not self.trained:
            self.train_initial_model()
        
        processed_text = self.preprocess_text(text)
        vectorized = self.vectorizer.transform([processed_text])
        prediction = self.model.predict(vectorized)[0]
        probability = self.model.predict_proba(vectorized)[0]
        
        is_spam = bool(prediction)
        confidence = probability[1] if is_spam else probability[0]
        
        return is_spam, float(confidence)
    
    def save_model(self):
        with open('spam_model.pkl', 'wb') as f:
            pickle.dump((self.vectorizer, self.model), f)
    
    def load_model(self):
        if os.path.exists('spam_model.pkl'):
            try:
                with open('spam_model.pkl', 'rb') as f:
                    self.vectorizer, self.model = pickle.load(f)
                self.trained = True
            except:
                pass

# Initialize spam detector
detector = SpamDetector()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/check', methods=['POST'])
def check_spam():
    data = request.get_json()
    
    if not data or 'content' not in data:
        return jsonify({'error': 'Content is required'}), 400
    
    title = data.get('title', '')
    content = data.get('content', '')
    url = data.get('url', '')
    
    # Combine title and content for analysis
    full_text = f"{title} {content}"
    
    # Predict spam
    is_spam, confidence = detector.predict(full_text)
    
    # Save to database
    article = NewsArticle(
        title=title,
        content=content,
        url=url,
        is_spam=is_spam,
        confidence=confidence
    )
    db.session.add(article)
    db.session.commit()
    
    return jsonify({
        'id': article.id,
        'is_spam': is_spam,
        'confidence': round(confidence * 100, 2),
        'message': 'This appears to be spam news.' if is_spam else 'This appears to be legitimate news.'
    })

@app.route('/api/history', methods=['GET'])
def get_history():
    limit = request.args.get('limit', 50, type=int)
    articles = NewsArticle.query.order_by(NewsArticle.timestamp.desc()).limit(limit).all()
    return jsonify([article.to_dict() for article in articles])

@app.route('/api/stats', methods=['GET'])
def get_stats():
    total = NewsArticle.query.count()
    spam_count = NewsArticle.query.filter_by(is_spam=True).count()
    legitimate_count = NewsArticle.query.filter_by(is_spam=False).count()
    
    return jsonify({
        'total': total,
        'spam': spam_count,
        'legitimate': legitimate_count,
        'spam_percentage': round((spam_count / total * 100) if total > 0 else 0, 2)
    })

@app.route('/api/retrain', methods=['POST'])
def retrain_model():
    # Fetch all articles from database for retraining
    articles = NewsArticle.query.all()
    
    if len(articles) < 10:
        return jsonify({'error': 'Need at least 10 articles to retrain'}), 400
    
    # Prepare training data
    X_train = [detector.preprocess_text(f"{a.title} {a.content}") for a in articles]
    y_train = [1 if a.is_spam else 0 for a in articles]
    
    # Retrain model
    X_vectorized = detector.vectorizer.fit_transform(X_train)
    detector.model.fit(X_vectorized, y_train)
    detector.save_model()
    
    return jsonify({'message': 'Model retrained successfully', 'samples': len(articles)})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
