from playwright.sync_api import sync_playwright
import json

def safe_text(locator):
    try:
        return locator.text_content().strip()
    except:
        return None

def safe_attr(locator, attr):
    try:
        return locator.get_attribute(attr)
    except:
        return None

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://ekantipur.com", wait_until="domcontentloaded", timeout=60000)

    # Click Entertainment section
    page.get_by_role("link", name="मनोरञ्जन").first.click()
    page.wait_for_selector("article", timeout=60000)

    articles = page.locator("article").all()
    entertainment_news = []

    for article in articles[:5]:
        title = safe_text(article.locator("h2").first)
        image_url = safe_attr(article.locator("img").first, "src") or safe_attr(article.locator("img").first, "data-src")
        author = safe_text(article.locator(".author").first)

        entertainment_news.append({
            "title": title,
            "image_url": image_url,
            "category": "मनोरञ्जन",
            "author": author
        })

    # Scroll for Cartoon
    page.mouse.wheel(0, 6000)
    page.wait_for_timeout(4000)

    cartoon_of_the_day = {
        "title": None,
        "image_url": None,
        "author": None
    }

    try:
        cartoon_section = page.locator("text=व्यंग्यिचत्र").first
        cartoon_article = cartoon_section.locator("..").locator("article").first

        cartoon_of_the_day["image_url"] = safe_attr(cartoon_article.locator("img").first, "src")
        cartoon_of_the_day["author"] = safe_text(cartoon_article.locator(".author").first)

    except:
        print("⚠️ Cartoon section not found, continuing safely...")

    final_output = {
        "entertainment_news": entertainment_news,
        "cartoon_of_the_day": cartoon_of_the_day
    }

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(final_output, f, ensure_ascii=False, indent=2)

    print("✅ Script finished WITHOUT crashing.")
    browser.close()
