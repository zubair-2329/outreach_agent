from pipeline import run_pipeline

industry = input("Enter Industry: ")

companies = run_pipeline(industry)

for company in companies:

    print("=" * 100)

    print(f"Company : {company['name']}")
    print(f"Website : {company['website']}")

    print("\nDescription:")
    print(company.get("description", ""))

    print("\nLeader:")

    if company["leaders"]:
        leader = company["leaders"][0]
        print(f"{leader.get('role')} : {leader.get('name')}")
    else:
        print("No leader found")

    print("\nCompany Emails:")

    if company["emails"]:
        for email in company["emails"]:
            print("-", email)
    else:
        print("No company email found")

    print("\nAI Opportunities:")

    for solution in company.get("ai_solutions", []):

        print(f"\n• {solution.get('title')}")
        print(solution.get("problem"))
        print(solution.get("solution"))

    print("\nEmail Subject:")
    print(company.get("cold_email_subject", ""))

    print("\nCold Email:\n")
    print(company.get("cold_email", ""))

    print("\n")