# Thirukkural Explorer

A simple and elegant web application built with Flask that lets you explore **Thirukkural** — the ancient Tamil text of 1330 verses written by Thiruvalluvar.

![Website Screenshot](static/screenshot.png)

## What is Thirukkural?

Thirukkural is one of the most celebrated works of Tamil literature, written by the poet-philosopher **Thiruvalluvar**. It consists of **1330 couplets (kurals)** divided into **134 chapters** across three sections:

- **Virtue (அறத்துப்பால்)** — 38 chapters
- **Wealth (பொருள்பால்** — 70 chapters
- **Love (இன்பப்பால்)** — 26 chapters

Each kural is a two-line poem that offers timeless wisdom on ethics, governance, love, and life.

## Features

- **Search by Number** — Enter any kural number (1–1330) to instantly view the verse
- **Random Kural** — Discover a random kural with the click of a button
- **Multiple Explanations** — Read Tamil explanations from three renowned scholars:
  - Mu. Varadarajan
  - Solomon Pappaiah
  - Kalaignar Karunanidhi
- **English Translation** — Every kural includes an English translation
- **Responsive Design** — Works on desktop and mobile browsers

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript (vanilla)
- **API:** [Tamil Kural API](https://tamil-kural-api.vercel.app/) (free, public API)

## Project Structure

```
thirukural-web/
├── app.py                # Flask application with API routes
├── requirements.txt      # Python dependencies
├── README.md
├── templates/
│   └── index.html        # Main HTML page with search UI
└── static/
    ├── style.css         # Styling
    └── screenshot.png    # Screenshot of the website
```

## How It Works

1. The user enters a kural number or clicks "Random Kural" on the web page.
2. JavaScript sends a `fetch` request to the Flask backend (`/kural/<number>` or `/random`).
3. Flask calls the **Tamil Kural API** to retrieve the kural data.
4. Flask normalizes the API response and returns it as JSON to the frontend.
5. The frontend renders the Tamil verse, English translation, and scholar explanations on the page.

## Getting Started

### Prerequisites

- Python 3.7 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/joshikaserlin2006-lang/thirukural-WEB.git
   cd thirukural-WEB
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and go to:
   ```
   http://127.0.0.1:5000
   ```

## API Reference

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Serves the main web page |
| `/kural/<number>` | GET | Returns a kural by number (1–1330) as JSON |
| `/random` | GET | Returns a random kural as JSON |

## License

This project is for educational purposes.
