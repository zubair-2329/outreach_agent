import json
import google.generativeai as genai

from config import GEMINI_API_KEY


class ColdEmailGenerator:

    def __init__(self):

        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def generate(self, companies):

        company_data = []

        for company in companies:

            leader_name = ""
            leader_role = ""

            if company["leaders"]:
                leader_name = company["leaders"][0].get("name", "")
                leader_role = company["leaders"][0].get("role", "")

            company_data.append({
                "name": company["name"],
                "description": company["description"],
                "leader": leader_name,
                "role": leader_role,
                "ai_solutions": company["ai_solutions"]
            })

        prompt = f"""
You are an AI Outreach Consultant.

Below are companies, their leaders and AI opportunities.

{json.dumps(company_data, indent=2)}

Generate ONE personalized cold email for EACH company.

Return ONLY JSON.

Format:

{{
    "Company Name": {{
        "subject": "",
        "email": ""
    }}
}}

Rules:

- Professional
- Personalized
- Address the leader by name
- Mention ONLY the provided AI opportunities
- Around 150-180 words
- No markdown
- No emojis
- End with a call to action
- Return JSON only
"""

        response = self.model.generate_content(prompt)

        text = response.text.strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "")
            text = text.strip()

        emails = json.loads(text)

        for company in companies:

            company_email = emails.get(company["name"], {})

            company["cold_email_subject"] = company_email.get("subject", "")
            company["cold_email"] = company_email.get("email", "")

        return companies