import re
import json
from app.utils import load_vulnerabilities


def parse_question_and_execute(question):
    """
    Reads the user question and figures out what to do.
    Returns a tuple with three values:
      - is_report (True/False): whether we need AI to generate a report
      - action_name (string): a label for what we did
      - result (string): the answer or data to return
    """
    question_lower = question.lower()
    data = load_vulnerabilities()

    # Check if the user wants a full vulnerability report
    if "report" in question_lower or "summary" in question_lower:
        return True, "Generate Report", json.dumps(data)

    # Check if the user is searching by CVE ID (e.g. "Find CVE-2024-1234")
    cve_match = re.search(r"(cve-\d{4}-\d{4,5})", question_lower)
    if cve_match:
        cve_id = cve_match.group(1).upper()

        found = []
        for item in data:
            if item.get("cve", "").upper() == cve_id:
                found.append(item)

        if found:
            return False, "Search by CVE (" + cve_id + ")", json.dumps(found[0])
        else:
            return False, "Search by CVE (" + cve_id + ")", "No vulnerability found."

    # Check if the user is searching by severity level
    severity_levels = ["critical", "high", "medium", "low"]
    for severity in severity_levels:
        if severity in question_lower:
            found = []
            for item in data:
                if item.get("severity", "").lower() == severity:
                    found.append(item)

            # Check if they want a count or a list
            if "how many" in question_lower or "count" in question_lower:
                count_text = "There are " + str(len(found)) + " " + severity.capitalize() + " vulnerabilities."
                return False, "Count by Severity (" + severity.capitalize() + ")", count_text
            else:
                return False, "Search by Severity (" + severity.capitalize() + ")", json.dumps(found)

    # Check if the user wants to see open vulnerabilities
    if "open" in question_lower:
        found = []
        for item in data:
            if item.get("status", "").lower() == "open":
                found.append(item)
        return False, "Search by Status (Open)", json.dumps(found)

    # If nothing matched, return a helpful message
    fallback = "I could not understand the query. Try asking about a CVE, severity, or to generate a report."
    return False, "Unknown Query", fallback
