from services.company_discovery import CompanyDiscovery
from services.website_scraper import WebsiteScraper
from services.solution_generator import AISolutionGenerator
from services.cold_email_generator import ColdEmailGenerator
from services.data_storage import DataStorage


def run_pipeline(industry):

    # Create Objects
    finder = CompanyDiscovery()
    scraper = WebsiteScraper()
    ai_generator = AISolutionGenerator()
    email_generator = ColdEmailGenerator()
    storage = DataStorage()

    # Module 1 - Company Discovery
    companies = finder.search(industry)

    # Safety: Keep only top 5 companies
    companies = companies[:5]

    # Module 2 - Website Scraping
    for company in companies:
        scraper.scrape(company)

    # Module 3 - AI Opportunities
    companies = ai_generator.generate(companies)

    # Module 4 - Cold Emails
    companies = email_generator.generate(companies)

    # Save Output
    storage.save(companies)

    return companies