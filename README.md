# alu-regex-data-extraction_-ishimwe1-collab-

 ALU Regex Data Extraction & Secure Validation
 Author
GitHub: ishimwe1-collab
Project: ALU Regex Data Extraction Assignment
 Project Overview

This project is a regex-based data extraction and validation system built in Python.
It processes raw, unstructured text from an external system and extracts structured, validated, and secure data.

The system demonstrates:

Pattern recognition using regular expressions
Data validation and filtering
Basic security-aware data handling
Structured JSON output generation
 Objectives

The program is designed to:

Extract structured data from messy real-world text
Validate ALU-specific email formats
Mask sensitive information (credit cards)
Clean and normalize extracted data
Detect suspicious or potentially malicious inputs
Output results in structured JSON format
 Project Structure
alu-regex-data-extraction/
│
├── input/
│   └── raw-text.txt              # Raw unstructured input data
│
├── src/
│   └── main.py                  # Main extraction & validation script
│
├── output/
│   └── sample-output.json       # Generated structured output
│
└── README.md
 Input Format

The system processes realistic messy text data, including:

Emails (valid and invalid)
Phone numbers (multiple formats)
Credit card numbers
URLs (including broken/malicious ones)
HTML snippets
SQL injection attempts
Random system logs
 Data Extraction Rules
 Emails

Extracted using regex and filtered to allow ONLY:

@alueducation.com
@alumni.alueducation.com
@si.alueducation.com

Invalid emails are automatically removed.

 Credit Cards
Detects 16-digit numbers (with spaces or dashes)
Masks output for security:
****-****-****-1234
 Phone Numbers

Supports multiple formats:

International (+250, +1)
Local formats
Parentheses and dashes

Invalid or non-phone numeric data is filtered out.

 URLs

Extracts only valid HTTP/HTTPS links and removes:

Broken URLs
Malformed strings
HTML injection fragments
 Suspicious Input Detection

The system flags:

<script> tags
SQL injection attempts (DROP TABLE, --)
Known malicious links
 Security Considerations

This project demonstrates defensive programming practices:

Sensitive data (credit cards) is masked before output
Only validated emails are accepted
Malicious patterns are detected and flagged
Input is never trusted directly
Regex is used cautiously to avoid over-matching
How to Run the Project
1. Clone the repository
git clone https://github.com/your-username/alu-regex-data-extraction.git
2. Navigate into project
cd alu-regex-data-extraction
3. Run the program
python3 src/main.py
 Output

The program generates a structured JSON file:

output/sample-output.json

Example structure:

{
  "emails": [],
  "credit_cards": [],
  "phone_numbers": [],
  "urls": [],
  "suspicious": []
}
 Technologies Used
Python 3
Regular Expressions (re module)
JSON handling
File I/O operations
 Key Learning Outcomes
Writing production-style regex patterns
Handling messy real-world data
Data validation and sanitization
Secure handling of sensitive information
Structuring clean JSON outputs
 Future Improvements
Add logging system for suspicious activity
Improve NLP-based detection for malicious input
Build API version using Flask/FastAPI
Add unit tests for regex validation
 Notes
This project was built as part of an academic assignment.
It prioritizes correctness, security awareness, and data integrity.
All regex patterns were carefully designed to handle realistic data variations.
