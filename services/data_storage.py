import json
import os


class DataStorage:

    def __init__(self):

        self.output_file = "outputs/companies.json"

        os.makedirs("outputs", exist_ok=True)

    def save(self, companies):

        with open(self.output_file, "w", encoding="utf-8") as file:

            json.dump(companies, file, indent=4)

        print(f"\nData saved to {self.output_file}")