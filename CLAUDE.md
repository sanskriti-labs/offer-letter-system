# Offer Letter System

## Project Overview
Automated offer letter generation and email delivery system for SanskritiLabs internship applicants.

## Purpose
Send personalized offer letters to internship applicants using existing Postfix mail server.

## Tech Stack
- **Python 3.12** - Core language
- **Jinja2** - HTML template rendering
- **WeasyPrint** - HTML to PDF conversion
- **openpyxl** - Excel file reading
- **smtplib/sendmail** - Email delivery via Postfix

## Project Structure
```
offer-letter-system/
├── applicant_list.xlsx          # Source data (75 applicants)
├── offerletter_real_temp.html   # Raw HTML template
├── logo.png                     # SanskritiLabs logo
├── msme-logo.png                # MSME logo
├── signature-goutham.png        # CEO signature
├── venv/                        # Python virtual environment
├── offer_letter/                # Python package
│   ├── __init__.py
│   ├── template.py              # Jinja2 template
│   ├── generator.py             # PDF generator
│   ├── emailer.py               # Email sender
│   └── cli.py                   # CLI interface
├── main.py                      # Entry point
├── requirements.txt             # Dependencies
├── CHANGELOG.md                 # Change log
└── CLAUDE.md                    # This file
```

## Template Variables
- `{{candidate_name}}` - Full name from Excel
- `{{employee_id}}` - Auto-generated (SL2025001, SL2025002...)
- `{{role}}` - Mapped from "Preferred Internship Domain"
- `{{start_date}}` - Formatted from "Available Start Date"
- `{{duration}}` - From "Internship Duration"

## Role Mapping
- "Full Stack Development" → "Associate Full Stack Engineer"
- "Data Science" → "Associate Data Science Engineer"
- "Backend Development" → "Associate Backend Engineer"
- "Frontend Development" → "Associate Frontend Engineer"
- "DevOps" → "Associate DevOps Engineer"
- Default → "Associate Software Engineer"

## Usage
```bash
# Dry run (no emails sent)
python main.py --dry-run

# Send all emails
python main.py

# Send first 5 emails (testing)
python main.py --limit 5

# Resume from previous run
python main.py --resume

# Verbose output
python main.py --verbose
```

## Email Delivery
Uses local Postfix via sendmail command for reliable delivery.
