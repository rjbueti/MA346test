import streamlit as st
import pandas as pd
import requests

st.title("Recent Crypto Currency Prices")

chosen_symbol = st.selectbox(
    "Choose a Crypto Currency:",
    ([
  'AAVE',
  'ADA',
  'ATOM',
  'AVAX',
  'BAT',
  'BCH',
  'BNB',
  'BSV',
  'BTC',
  'COMP',
  'DAI',
  'DASH',
  'DOGE',
  'DOT',
  'ENJ',
  'EOS',
  'ETC',
  'ETH',
  'FIL',
  'IOTX',
  'LINK',
  'LSK',
  'LTC',
  'LUNA',
  'MATIC',
  'MIOTA',
  'MKR',
  'NAV',
  'NEO',
  'NMC',
  'OMG',
  'PPC',
  'RDD',
  'RVN',
  'SOL',
  'STEEM',
  'THETA',
  'TRX',
  'UNI',
  'USDC',
  'USDT',
  'XLM',
  'XLM',
  'XMR',
  'XNO',
  'XPM',
  'XRP',
  'XTZ',
  'ZEC'
]),
)

st.write("You selected:", chosen_symbol)
def get_crypto_prices(symbol):
    url = f"https://data.alpaca.markets/v1beta3/crypto/us/bars?symbols={symbol}%2FUSD&timeframe=1Min&limit=1000&sort=asc"
    headers = {"accept": "application/json"}
    response = requests.get(url, headers=headers)
    df = pd.DataFrame(response.json()['bars'][f'{symbol}/USD'])
    df = df[['t','o','h','l','c','n','v','vw']]
    df.columns = [
        'Timestamp',
        'Opening price',
        'High price',
        'Low price',
        'Closing price',
        'Bar volume',
        'Trade count',
        'Volume weighted average price',
    ]
    df[['Opening price','High price','Low price','Closing price','Volume weighted average price']] = \
        df[['Opening price','High price','Low price','Closing price','Volume weighted average price']].round(2)
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    return df
df = get_crypto_prices(chosen_symbol)
st.write(df)

column = st.selectbox(
    "Choose a quantity:",
    df.columns[1:],
)

st.line_chart(data=df, x='Timestamp', y=column)