import re
import pandas as pd


def preprocess(data: str) -> pd.DataFrame:
    data = data.replace("\u202f", " ").replace("\xa0", " ")
    pattern = (
        r"(?m)^\[?(\d{1,2}/\d{1,2}/\d{2,4}),\s+"
        r"(\d{1,2}:\d{2}(?::\d{2})?(?:\s?[APMapm]{2})?)\]?\s*-?\s*"
        r"([^:\n]+?):\s*(.+)$"
    )
    matches = re.findall(pattern, data)

    if not matches:
        return pd.DataFrame(
            columns=[
                "messages", "datetime", "user",
                "year", "month", "date", "hour", "minute",
            ]
        )

    rows = []
    for date_str, time_str, user, message in matches:
        dt = pd.to_datetime(f"{date_str} {time_str}", dayfirst=True, errors="coerce")
        rows.append((message.strip(), dt, user.strip()))

    df = pd.DataFrame(rows, columns=["messages", "datetime", "user"])
    df = df.dropna(subset=["datetime"]).copy()
    df["messages"] = df["messages"].astype(str)
    df["year"] = df["datetime"].dt.year
    df["month"] = df["datetime"].dt.month_name()
    df["date"] = df["datetime"].dt.day
    df["hour"] = df["datetime"].dt.hour
    df["minute"] = df["datetime"].dt.minute
    return df