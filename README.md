# 🛡️ Spam News Detection

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3.2-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

AI-powered web application to detect spam and fake news articles using machine learning.

[Demo](#demo) • [Features](#features) • [Installation](#installation) • [Usage](#usage) • [API](#api-endpoints)

</div>

---

## 📸 Demo

![Spam News Detection Interface](https://via.placeholder.com/800x400/667eea/ffffff?text=Add+Your+Screenshot+Here)

> **Note:** Add your application screenshots to make the repo more attractive!

## ✨ Features

- 🤖 **Machine Learning Detection**: Uses TF-IDF vectorization and Naive Bayes classifier
- 💾 **Database Storage**: SQLite database stores all analyzed articles
- 📊 **Real-time Statistics**: View spam detection rates and history
- 🎨 **Modern UI**: Responsive and intuitive web interface
- 🔄 **Model Retraining**: Ability to retrain the model with new data
- ⚡ **Fast & Lightweight**: Quick analysis with minimal dependencies
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile devices

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Database**: SQLite with SQLAlchemy ORM
- **ML**: scikit-learn (TF-IDF + Multinomial Naive Bayes)
- **Frontend**: HTML, CSS, JavaScript (Vanilla)

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone https://github.com/Jo-nah-cyber/spam-news-detection.git
cd spam-news-detection
```

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

## 💻 Usage

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Enter a news article title and content, then click "Analyze Article"

## 🔌 API Endpoints

- `POST /api/check` - Analyze a news article for spam
  - Body: `{"title": "...", "content": "...", "url": "..."}`
  - Returns: `{"is_spam": bool, "confidence": float, "message": "..."}`

- `GET /api/history?limit=50` - Get recent analyzed articles

- `GET /api/stats` - Get statistics on analyzed articles

- `POST /api/retrain` - Retrain the model with stored articles

## ⚙️ How It Works

1. **Text Preprocessing**: Converts text to lowercase and removes special characters
2. **Vectorization**: Uses TF-IDF to convert text into numerical features
3. **Classification**: Multinomial Naive Bayes model predicts spam probability
4. **Storage**: Results saved to SQLite database for tracking and retraining

## 🧪 Sample Test Cases

Try these examples to test the system:

**Spam Examples:**
- "SHOCKING: You won't believe what happened next! Click here now!"
- "Free money! Get rich quick! Limited time offer!"
- "Doctors hate this one weird trick!"

**Legitimate Examples:**
- "The government announced new economic policies today."
- "Scientists publish research findings on climate change."
- "Local community organizes charity event for hospital."

## 📁 Project Structure

```
spam-news-detection/
├── app.py                 # Flask application and ML model
├── requirements.txt       # Python dependencies
├── spam_news.db          # SQLite database (created on first run)
├── spam_model.pkl        # Trained model (created on first run)
├── templates/
│   └── index.html        # Frontend interface
└── README.md
```

## 🚀 Future Enhancements

- 🧠 Add more sophisticated NLP features
- 🤖 Implement deep learning models (BERT, transformers)
- ✅ Add source credibility checking
- 🔄 Implement user feedback loop for model improvement
- 🔐 Add API authentication
- ☁️ Deploy to cloud platform (AWS/Azure/Heroku)
- 📰 Add news source verification
- 📊 Enhanced analytics dashboard

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Jo-nah-cyber**
- GitHub: [@Jo-nah-cyber](https://github.com/Jo-nah-cyber)

## ⭐ Show your support

Give a ⭐ if this project helped you!

---

<div align="center">
Made with ❤️ by Jo-nah-cyber
</div>

**project look **
<img width="1479" height="937" alt="image" src="https://github.com/user-attachments/assets/494c611f-6bfd-4920-92e7-464e5cd3ab3f" />

