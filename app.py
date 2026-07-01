from services.company_discovery import CompanyDiscovery


finder = CompanyDiscovery()

industry = input("Enter Industry: ")

companies = finder.search(industry)

print(companies)
print(f"\nTotal companies found: {len(companies)}")

print("\nCompanies Found\n")

for company in companies:

    print("=" * 50)

    print(f"Company : {company['name']}")

    print(f"Website : {company['website']}")

    print(f"Description : {company['description']}")