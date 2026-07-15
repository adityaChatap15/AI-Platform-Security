import google.generativeai as genai
import json
from app.config import settings
from app.logger import app_logger

# Connect to the Gemini AI service using our API key
genai.configure(api_key=settings.gemini_api_key)


def generate_report(vulnerability_data):
    """
    Sends vulnerability data to the Gemini AI and asks it to write a report.
    If the AI call fails, it falls back to a basic manual report.
    """
    prompt = (
        "You are an expert Security Operations Assistant. "
        "Analyze the following vulnerability dataset and generate an Executive Summary Report. "
        "Highlight the most critical issues and summarize the overall security posture.\n\n"
        "Data:\n" + vulnerability_data
    )

    try:
        print('AI reportv genration starts')
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        print('Generated Report Using AI')
        return response.text
    except Exception as e:
        app_logger.error("Gemini API generation failed: " + str(e))
        # If AI fails, generate a basic report manually
        return generate_manual_report(vulnerability_data)


def generate_manual_report(vulnerability_data):
    """
    Creates a simple report by counting vulnerabilities manually.
    Used as a fallback when the AI service is not available.
    """
    try:
        data = json.loads(vulnerability_data)

        total = len(data)
        critical = 0
        high = 0
        open_vulns = 0

        for item in data:
            if item.get("severity", "").lower() == "critical":
                critical = critical + 1
            if item.get("severity", "").lower() == "high":
                high = high + 1
            if item.get("status", "").lower() == "open":
                open_vulns = open_vulns + 1

        report = "### Executive Vulnerability Summary (Fallback Generated)\n\n"
        report = report + "- **Total Vulnerabilities**: " + str(total) + "\n"
        report = report + "- **Open Vulnerabilities**: " + str(open_vulns) + "\n"
        report = report + "- **Critical Severity**: " + str(critical) + "\n"
        report = report + "- **High Severity**: " + str(high) + "\n"

        return report

    except Exception as e:
        app_logger.error("Manual report generation failed: " + str(e))
        return "Failed to generate report."
