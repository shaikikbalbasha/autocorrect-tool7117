from flask import Flask, render_template, request
from autocorrect_app import correct_text  # This imports your AI logic

app = Flask(__name__)  # Create Flask app

@app.route('/', methods=['GET', 'POST'])
def index():
    corrected = ""
    if request.method == 'POST':
        user_input = request.form['input_text']  # Get text from user
        corrected = correct_text(user_input)     # Use AI to correct it
    return render_template('index.html', corrected=corrected)  # Show result

if __name__ == '__main__':
    app.run(debug=True)  # Run the app
