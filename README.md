# Anti Scam — Discord Bot

**Anti Scam** is an efficient Discord bot built with **Python 3.14** [partially to play with the new syntax and typing in python] and **discord.py** to automatically detect and block **zombie scam messages** — those annoying spam messages sent by hacked user accounts across all channels.


> Designed to protect your community to prevent from damage spreading.

## Setup:


```bash
git clone https://github.com/tawfiqkhalilieh/anti-scam.git
cd anti-scam
```

```bash
python -m venv env
source env/bin/activate   # On Windows: env\Scripts\activate
```

```bash
pip install -r requirements.txt
```

```bash
cp secret.example.py secret.py
```

### Then open `secret.py` and set your values:

```python
REGISTERED_SERVERS: list = ['YOUR_SERVER_ID_HERE']
TOKEN: str = 'YOUR_DISCORD_BOT_TOKEN'
```

## Run the bot:

```bash
python main.py
```


