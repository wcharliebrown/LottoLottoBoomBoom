# Lotto Lotto Boom Boom

![Lotto Lotto Boom Boom screenshot](public_html/Screenshot.png)

A lottery number picker web app with entropy-based randomness. Users generate numbers for Florida Lotto, Mega Millions, Powerball, Cash 4 Life, and Texas Lotto.

## How It Works

Number generation is seeded using two entropy sources:

1. **Server-side** — `random.php` returns 16 cryptographically random bytes (via PHP's `random_bytes()`), base64-encoded.
2. **User interaction** — when the user clicks/taps the canvas, pixel data under the cursor is sampled and hashed.

Both sources are fed into `cyrb128` (a 128-bit hash) and then into `sfc32` (a fast, high-quality PRNG). The result is a Fisher-Yates shuffle of the number pool for the selected game.

## Pages

| URL | Title | Description |
|-----|-------|-------------|
| `/random1.html` | The Abyss | Stare at an animated noise canvas; tap it to pick numbers |
| `/random2.html` | Say When | Stop a rolling animation to lock in your numbers |
| `/random3.html` | Lucky Words | Word-based interaction to generate numbers |

## Supported Games

| Game | Main Balls | Pool | Bonus Ball | Pool |
|------|-----------|------|-----------|------|
| Florida Lotto | 6 | 1–53 | — | — |
| Texas Lotto | 6 | 1–54 | — | — |
| Mega Millions | 5 | 1–70 | 1 | 1–25 |
| Powerball | 5 | 1–69 | 1 | 1–26 |
| Cash 4 Life | 5 | 1–60 | 1 | 1–4 |

## Project Structure

```
LottoLottoBoomBoom/
├── public_html/          # Web root
│   ├── random1.html      # The Abyss page
│   ├── random2.html      # Say When page
│   ├── random3.html      # Lucky Words page
│   ├── random.php        # Entropy endpoint (returns random bytes as JSON)
│   ├── random.css        # Shared styles
│   ├── White_Ball.png    # Ball graphic
│   └── images/           # Game logo images
├── get_winning_numbers.py  # Selenium scraper for Florida Lottery results
├── get_winning_numbers.sh  # Shell wrapper for the scraper
└── florida_lottery_results.csv  # Scraped winning numbers
```

## Local Development

Requires Docker.

```bash
docker run -d \
  --name lottolottoboom \
  -p 8080:80 \
  -v "$(pwd)/public_html":/var/www/html \
  php:8.2-apache
```

Then open http://localhost:8080/random1.html

```bash
# Stop and remove the container
docker stop lottolottoboom && docker rm lottolottoboom
```

## Winning Numbers Scraper

`get_winning_numbers.py` uses Selenium with headless Chrome to scrape recent results for Powerball, Mega Millions, and Florida Lotto from floridalottery.com and writes them to `florida_lottery_results.csv`.

```bash
python3 get_winning_numbers.py
```

Requires `selenium` and a compatible ChromeDriver on your PATH.

---

*For entertainment purposes only. Please [play responsibly](https://floridalottery.com/play-responsibly).*
