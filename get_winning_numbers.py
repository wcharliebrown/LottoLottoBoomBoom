#!/usr/bin/env python3

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from datetime import datetime
import time
import csv
import re

TARGET_GAMES = ["Powerball", "Mega Millions", "Florida Lotto"]
CSV_FILE = "florida_lottery_results.csv"

def fetch_lottery_results():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    driver = webdriver.Chrome(options=options)

    results = []

    try:
        driver.get("https://floridalottery.com/games/winning-numbers")
        time.sleep(3)

        games = driver.find_elements(By.CSS_SELECTOR, "div.drawgameteaser article.draw-game-teaser")
        for game in games:
            try:
                game_name = game.find_element(By.CSS_SELECTOR, "h3 img").get_attribute("alt")
                if game_name not in TARGET_GAMES:
                    continue

                # Extract date
                date_text = game.find_element(By.CSS_SELECTOR, "p.draw-date").text.strip()
                date = datetime.strptime(date_text.replace(",", ""), "%a %b %d %Y").strftime("%Y-%m-%d")

                # Get all numbers from the main draw
                main_numbers = game.find_elements(By.CSS_SELECTOR, "ul.game-numbers:not(.game-numbers--double-play) li")
                numbers = []
                special_ball = ""

                for li in main_numbers:
                    classes = li.get_attribute("class")
                    val = li.text.strip()
                    if "bonus" in classes:
                        # Extract only the integer value at the end of val
                        match = re.search(r'(\d+)$', val.strip())
                        special_ball = match.group(1) if match else ""
                    elif val:
                        numbers.append(val)

                results.append({
                    "Game": game_name,
                    "Date": date,
                    "Main Numbers": " ".join(numbers),
                    "Special Ball": special_ball
                })

                # Now check for double play (if it exists)
                double_play_numbers = game.find_elements(By.CSS_SELECTOR, "ul.game-numbers--double-play li")
                if double_play_numbers:
                    double_numbers = []
                    double_special = ""
                    for li in double_play_numbers:
                        classes = li.get_attribute("class")
                        val = li.text.strip()
                        if "bonus" in classes:
                            # Extract only the integer value at the end of val
                            match = re.search(r'(\d+)$', val.strip())
                            double_special = match.group(1) if match else ""
                        elif val:
                            double_numbers.append(val)

                    results.append({
                        "Game": f"{game_name} (Double Play)",
                        "Date": date,
                        "Main Numbers": " ".join(double_numbers),
                        "Special Ball": double_special
                    })

            except Exception as e:
                print("⚠️ Error parsing a game block:", e)

    finally:
        driver.quit()

    # Write results to CSV
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Game", "Date", "Main Numbers", "Special Ball"])
        writer.writeheader()
        writer.writerows(results)

    print(f"✅ Saved to {CSV_FILE}")

if __name__ == "__main__":
    fetch_lottery_results()