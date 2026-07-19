import json
import google.generativeai as genai

from config import GEMINI_API_KEY


class AISolutionGenerator:

    def __init__(self):

        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def generate(self, companies):

        company_data = []

        for company in companies:

            company_data.append({
                "name": company["name"],
                "description": company["description"]
            })

        prompt = f"""
You are a Senior AI Solutions Consultant.

Below are companies with their descriptions.

{json.dumps(company_data, indent=2)}

For EACH company generate EXACTLY TWO unique AI opportunities.

Return ONLY JSON.

Format:

{{
    "Company Name": [
        {{
            "title":"",
            "problem":"",
            "solution":"",
            "business_impact":[]
        }},
        {{
            "title":"",
            "problem":"",
            "solution":"",
            "business_impact":[]
        }}
    ]
}}

Rules:

- Exactly TWO opportunities.
- Make them business specific.
- Do NOT suggest generic chatbots unless appropriate.
- Focus on ROI.
- Return JSON only.
"""

        response = self.model.generate_content(prompt)

        text = response.text.strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "")
            text = text.strip()

        all_solutions = json.loads(text)

        for company in companies:

            company["ai_solutions"] = all_solutions.get(
                company["name"],
                []
            )

        return companies