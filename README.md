# AI Outreach Agent

An end-to-end AI-powered outreach automation pipeline that discovers companies in a given industry, identifies key decision-makers, gathers company information, generates business-specific AI opportunities, and creates personalized cold emails for outreach.

---

## Project Overview

The AI Outreach Agent helps automate the initial stages of B2B outreach by combining web scraping and Large Language Models (LLMs).

Given an industry, the application:

1. Discovers the top companies.
2. Identifies key leadership.
3. Collects company information.
4. Generates AI transformation opportunities.
5. Creates personalized cold emails.
6. Stores the results in JSON format.

The project follows a modular pipeline architecture, making each stage reusable and easy to maintain.

---

## Features

- Discover the top 5 companies in an industry.
- Identify company leaders (CEO, CTO, CFO, etc.).
- Scrape company descriptions and public company email addresses.
- Generate two business-specific AI opportunities for each company.
- Generate personalized cold emails based on the identified opportunities.
- Save structured results as JSON.
- Modular service-based architecture.

---

## Workflow

```
User Input (Industry)
        │
        ▼
Company Discovery
        │
        ▼
Leadership Discovery
        │
        ▼
Website Scraper
        │
        ▼
AI Opportunity Generator
        │
        ▼
Cold Email Generator
        │
        ▼
JSON Storage
```

---

## Project Structure

```
outreach_agent/
│
├── app.py
├── pipeline.py
├── config.py
├── requirements.txt
├── README.md
│
├── services/
│   ├── company_discovery.py
│   ├── website_scraper.py
│   ├── solution_generator.py
│   ├── cold_email_generator.py
│   └── data_storage.py
│
├── outputs/
│   └── companies.json
│
└── .env
```

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| AI Model | Gemini 2.5 Flash |
| Web Scraping | Requests + BeautifulSoup |
| Data Format | JSON |
| Environment | VS Code |
| Version Control | Git |

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd outreach_agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Usage

Run the application:

```bash
python flask_app.py
```

Enter an industry when prompted:

```
Enter Industry:
Healthcare
```

The application will automatically execute the complete outreach pipeline and save the generated results to:

```
outputs/companies.json
```

---

## Sample Output

Each company contains:

- Company Name
- Website
- Description
- Leadership Information
- Company Emails (if available)
- AI Opportunities
- Personalized Cold Email

---

## Challenges Faced

### 1. Executive Email Availability

Executive email addresses are generally not publicly available.

Instead of generating fake email addresses, the project generates personalized outreach drafts and leaves contact enrichment as a future enhancement using services such as Apollo or Hunter.

### 2. API Optimization

Initially, multiple Gemini API calls were made for each company.

The architecture was optimized to batch requests, reducing the workflow to only **three Gemini API calls**:

- Company Discovery
- AI Opportunity Generation
- Cold Email Generation

### 3. Website Restrictions

Some company websites prevent scraping by returning HTTP 403 responses.

When this occurs, the application preserves the existing company information instead of failing.

---

## Future Improvements

- Integrate Hunter.io or Apollo for verified business email enrichment.
- Store data in PostgreSQL or MongoDB.
- Add a Flask or React dashboard.
- Schedule automated outreach campaigns.
- Track email delivery and responses.
- Deploy as a cloud-based application.

---

## Author

**Mohammad Zubair Ahmed**

B.Tech - Artificial Intelligence & Machine Learning

Python | AI/ML | Generative AI | Web Scraping