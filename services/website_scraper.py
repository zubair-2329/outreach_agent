import re
import requests
from bs4 import BeautifulSoup


class WebsiteScraper:

    def scrape(self, company):

        url = company["website"]

        try:
            response = requests.get(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            # -----------------------------
            # Description
            # -----------------------------
            meta = soup.find("meta", attrs={"name": "description"})

            if meta and meta.get("content"):
                company["description"] = meta["content"]
            else:
                company["description"] = company.get("search_description", "")

            # -----------------------------
            # Emails
            # -----------------------------
            email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

            emails = list(set(re.findall(email_pattern, response.text)))

            company["emails"] = emails

        except Exception as e:

            print(f"\nError scraping {url}")

            print(e)

        return company