import asyncio
import re
from html import unescape

import feedparser
from desktop_notifier import DesktopNotifier


RSS_FEED_URL = "https://feeds.bbci.co.uk/news/rss.xml"
MAX_HEADLINES = 5
DELAY_SECONDS = 2

notifier = DesktopNotifier(app_name="News Notifier")


def clean_text(value):
    """Remove HTML tags and clean the text."""
    text = re.sub(r"<[^>]+>", " ", value or "")
    text = unescape(text)
    return re.sub(r"\s+", " ", text).strip()


async def main():
    try:
        feed = feedparser.parse(RSS_FEED_URL)

    except Exception as error:
        print(f"Error retrieving news: {error}")
        return

    if not feed.entries:
        print("No headlines found.")
        print("Check your internet connection or RSS feed URL.")
        return

    headlines = feed.entries[:MAX_HEADLINES]

    print(f"Found {len(headlines)} news headlines.\n")

    for entry in headlines:
        title = clean_text(entry.get("title", "News Update"))
        summary = clean_text(entry.get("summary", ""))

        if not title:
            title = "News Update"

        if not summary:
            summary = "Open the news website to read the full story."

        try:
            await notifier.send(
                title=title,
                message=summary[:250]
            )

            print(f"Notification requested: {title}")

        except Exception as error:
            print(f"Could not display notification: {error}")


        await asyncio.sleep(DELAY_SECONDS)

    print("\nNews notification process completed.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nProgram stopped by the user.")