from flask import Flask, render_template, request
import pandas as pd
import random
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# -------- Dummy AI Functions --------
def generate_content(product, language):
    ideas = [
        f"Discover the future of {product} with our AI-powered innovation!",
        f"Boost your sales by choosing {product} trusted by thousands worldwide.",
        f"Your {product} deserves attention – let's make it go viral!",
        f"Eco-friendly and powerful – our {product} redefines quality.",
    ]
    return random.choice(ideas) + f" [Language: {language}]"


def analyze_review(review, language):
    sentiments = ["Positive 😊", "Neutral 😐", "Negative 😡"]
    return f"Review ({language}): {review}<br><b>Sentiment:</b> {random.choice(sentiments)}"


# -------- Routes --------
@app.route('/')
def index():
    return render_template('index.html')


# ---- Marketing Assistant ----
@app.route('/marketing')
def marketing():
    return render_template('marketing.html')


@app.route('/generate', methods=['POST'])
def generate():
    product = request.form['product']
    language = request.form['language']
    result = generate_content(product, language)
    return render_template('marketing_result.html', product=product, result=result)


# ---- Sales Insights ----
@app.route('/upload_sales', methods=['GET', 'POST'])
def upload_sales():
    if request.method == 'POST':
        file = request.files['file']
        if not file:
            return "No file uploaded!"

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        df = pd.read_csv(filepath)

        summary = {
            "total_sales": df["Sales"].sum(),
            "avg_sales": df["Sales"].mean(),
            "top_product": df.groupby("Product")["Sales"].sum().idxmax(),
            "top_region": df.groupby("Region")["Sales"].sum().idxmax(),
        }

        preview = df.head().to_html(classes="table table-bordered", index=False)

        return render_template("sales_result.html", summary=summary, preview=preview)

    return render_template("sales_upload.html")


# ---- Review Analyzer ----
@app.route('/review')
def review():
    return render_template('review.html')


@app.route('/analyze_review', methods=['POST'])
def analyze():
    review = request.form['review']
    language = request.form['language']
    result = analyze_review(review, language)
    return render_template('review_result.html', review=review, result=result)


if __name__ == '__main__':
    app.run(debug=True)













