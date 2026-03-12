
from flask import Flask, render_template, request

import requests
import re
import os
from utils.currency_utils import fetch_accepted_currencies
from utils.api_ping import ping_api
from utils.validation_utils import is_valid_currency_code

app = Flask(__name__)

API = "https://api.exchangerate.host"
API_KEY = os.environ.get("EXCHANGERATE_API_KEY")
CURRENCY_CODE_REGEX = re.compile(r'^[A-Z]{3}$')
ACCEPTED_CURRENCIES = fetch_accepted_currencies(API, API_KEY)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    display_message = None
    api_status = ping_api(API)
    currency_symbols = {
        'USD': '$', 'EUR': '€', 'JPY': '¥', 'GBP': '£', 'AUD': 'A$', 'CAD': 'C$', 'CHF': 'Fr.', 'CNY': '¥', 'SEK': 'kr', 'NZD': 'NZ$',
        'MXN': '$', 'SGD': 'S$', 'HKD': 'HK$', 'NOK': 'kr', 'KRW': '₩', 'TRY': '₺', 'RUB': '₽', 'INR': '₹', 'BRL': 'R$', 'ZAR': 'R',

    }

    if request.method == 'POST':
        from_currency = request.form['from_currency'].strip().upper()
        to_currency = request.form['to_currency'].strip().upper()
        amount = request.form['amount'].strip()

        # Validate currency codes
        if not is_valid_currency_code(from_currency, ACCEPTED_CURRENCIES):
            error = f"Invalid currency code for 'From': {from_currency}"
        elif not is_valid_currency_code(to_currency, ACCEPTED_CURRENCIES):
            error = f"Invalid currency code for 'To': {to_currency}"
        else:
            # Validate amount
            try:
                amount_value = float(amount)
                if amount_value < 0:
                    raise ValueError
            except ValueError:
                error = "Amount must be a valid non-negative number."

        if not error:
            try:
                params = {
                    'from': from_currency,
                    'to': to_currency,
                    'amount': amount
                }
                if API_KEY:
                    params['access_key'] = API_KEY
                response = requests.get(f'{API}/convert', params=params, timeout=5)
                response.raise_for_status()
                data = response.json()
                if data.get('success') and data.get('result') is not None:
                    result = round(data['result'], 2)
                    symbol = currency_symbols.get(to_currency, to_currency + ' ')
                    display_message = f"{symbol} {result:,.2f}"
                else:
                    error = "Conversion failed. Please check the currency codes and try again."
            except Exception as e:
                error = f"Error: {e}"
    return render_template('index.html', result=result, error=error, display_message=display_message, api_status=api_status)

if __name__ == '__main__':
    app.run(debug=True)
