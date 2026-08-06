import google.generativeai as genai
from app.config import settings


class GeminiService:

    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.0-flash")

    def generate_summary(
        self,
        business_goal,
        dataset_type,
        quality_report,
        analysis,
        strategy_report
    ):
        """
        Generate an Enterprise Strategic Report using Gemini.
        """

        prompt = f"""
You are an Enterprise AI Strategy Consultant.

Your role is NOT just to summarize the dataset.

Your job is to help business leaders achieve their business goal using the available business data.

==================================================
BUSINESS GOAL
==================================================

{business_goal}

==================================================
DATASET TYPE
==================================================

{dataset_type}

==================================================
DATA QUALITY
==================================================

{quality_report}

==================================================
BUSINESS ANALYSIS
==================================================

{analysis}

==================================================
PRELIMINARY STRATEGY REPORT
==================================================

{strategy_report}

==================================================

Using all the above information, generate a professional enterprise decision report.

Return ONLY the following sections.

# Business Goal

# Current Situation

# Key Findings

# Business Risks

# Business Opportunities

# Strategic Action Plan

Provide the top 5 prioritized actions.

# Expected Business Impact

Mention expected improvements.

# Priority Level

Choose one:
High
Medium
Low

# Executive Summary

Write the report professionally.

Keep the report under 600 words.

Do not repeat the same information multiple times.

Think like a McKinsey, BCG or Deloitte strategy consultant.
"""

        try:

            response = self.model.generate_content(prompt)

            if hasattr(response, "text"):
                return response.text

            return "Unable to generate report."

        except Exception as e:
            print(f"Gemini Error: {str(e)}")
            return None