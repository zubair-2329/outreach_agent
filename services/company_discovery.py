import json
import google.generativeai as genai

from config import GEMINI_API_KEY


class CompanyDiscovery:

    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def search(self, industry):

        prompt = f"""
You are an expert business research assistant.

Industry:
{industry}

Find 10 REAL companies in this industry.

Return ONLY valid JSON.

Return EXACTLY this structure:

[
    {{
        "name": "",
        "website": "",
        "description": "",
        "search_description": "",
        "leaders": [
            {{
                "name": "",
                "role": ""
            }}
        ],
        "emails": [],
        "ai_solutions": [],
        "cold_email": ""
    }}
]

Rules:

1. Use ONLY official company websites.
2. Include up to 5 CURRENT leaders.
3. Every leader MUST be an object with:
   - name
   - role
4. Do NOT return leader names as strings.
5. description must be empty.
6. search_description must be empty.
7. emails must be [].
8. ai_solutions must be [].
9. cold_email must be "".
10. No markdown.
11. No explanation.
12. JSON only.
"""

        response = self.model.generate_content(prompt)

        text = response.text.strip()

        # Remove markdown if Gemini returns it
        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "")
            text = text.strip()

        companies = json.loads(text)

        # -----------------------------
        # Validate and clean response
        # -----------------------------
        for company in companies:

            company.setdefault("description", "")
            company.setdefault("search_description", "")
            company.setdefault("emails", [])
            company.setdefault("ai_solutions", [])
            company.setdefault("cold_email", "")

            if "leaders" not in company:
                company["leaders"] = []

            cleaned_leaders = []

            for leader in company["leaders"]:

                if isinstance(leader, dict):

                    cleaned_leaders.append({
                        "name": leader.get("name", ""),
                        "role": leader.get("role", "")
                    })

                elif isinstance(leader, str):

                    cleaned_leaders.append({
                        "name": leader,
                        "role": "Unknown"
                    })

            company["leaders"] = cleaned_leaders

        return companies