from ddgs import DDGS


class CompanyDiscovery:

    def search(self, industry, max_results=10):

        query = f"top {industry} companies official websites"

        companies = []

        blocked_domains = [
            "wikipedia.org",
            "investopedia.com",
            "finance.yahoo.com",
            "indeed.com",
            "companiesmarketcap.com",
            "disfold.com",
            "grokipedia.com"
        ]

        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=max_results)

            for result in results:

                website = result.get("href", "")

                # Skip unwanted websites
                if any(domain in website for domain in blocked_domains):
                    continue

                company = {
                   
    "name": result.get("title"),
    "website": website,
    "description": "",
    "search_description": result.get("body"),
    "leaders": [],
    "emails": [],
    "ai_solutions": [],
    "cold_email": ""
}
                

                companies.append(company)

        return companies