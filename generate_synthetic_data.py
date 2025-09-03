#!/usr/bin/env python3
"""
Generate a synthetic telehealth reviews dataset for educational analysis.
No real patient data is used or required.
"""
import csv, random, re, datetime
from pathlib import Path

random.seed(42)

N = 400
age_groups = ["18-29", "30-44", "45-64", "65+"]
regions = ["Rural-BC", "Urban-BC", "Northern-BC", "Coastal-BC"]
platforms = ["Zoom", "Teams", "ClinicPortal", "PhoneCall"]

positive_phrases = [
    "the appointment was convenient",
    "the doctor explained things clearly",
    "it saved me travel time",
    "easy to schedule",
    "felt listened to",
    "follow-up instructions were helpful",
    "video quality was good",
    "the nurse was kind",
]
negative_phrases = [
    "long wait time",
    "video kept freezing",
    "hard to log in",
    "audio was unclear",
    "instructions were confusing",
    "the call dropped",
    "did not feel heard",
    "had trouble finding the link",
]
neutral_phrases = [
    "the appointment started on time",
    "it was okay overall",
    "I prefer in-person for some issues",
    "the form took a while",
    "had to reschedule once",
    "it worked fine this time",
]

def make_comment(platform):
    sentiment = random.choices(["positive","negative","neutral"], weights=[0.45,0.35,0.20])[0]
    if sentiment == "positive":
        core = random.choice(positive_phrases)
    elif sentiment == "negative":
        core = random.choice(negative_phrases)
    else:
        core = random.choice(neutral_phrases)

    extras = []
    if random.random() < 0.3:
        extras.append(random.choice(positive_phrases))
    if random.random() < 0.3:
        extras.append(random.choice(negative_phrases))
    if random.random() < 0.2:
        extras.append(random.choice(neutral_phrases))
    random.shuffle(extras)

    text = f"My telehealth visit on {platform}: {core}."
    if extras:
        text += " " + " ".join(s.capitalize() + "." for s in extras)
    return sentiment, text

def main():
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "telehealth_reviews.csv"
    data_path.parent.mkdir(parents=True, exist_ok=True)

    start_date = datetime.date(2024, 9, 1)
    with data_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["review_id","date","platform","region","age_group","sentiment_label","comment"])
        for i in range(N):
            platform = random.choice(platforms)
            sentiment, comment = make_comment(platform)
            row = [
                f"R{i:04d}",
                str(start_date + datetime.timedelta(days=random.randint(0, 365))),
                platform,
                random.choice(regions),
                random.choice(age_groups),
                sentiment,
                comment,
            ]
            writer.writerow(row)
    print(f"Wrote {data_path}")

if __name__ == "__main__":
    main()
