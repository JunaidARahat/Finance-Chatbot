from flask import Flask, render_template, request
from dotenv import load_dotenv
from financebot.bot import FinanceBot

app = Flask(__name__)

load_dotenv()

# Initialize the FinanceBot
finance_bot = FinanceBot()

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    input_text = msg
    result = finance_bot.get_response(input_text)
    print("Response : ", result)
    return str(result)

if __name__ == '__main__':
    app.run(debug=True)