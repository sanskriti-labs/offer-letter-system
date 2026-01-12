# Offer Letter System

Automated offer letter generation and email delivery system for SanskritiLabs internship applicants.

## Overview

This system automates the process of sending personalized internship offer letters to applicants via email. It reads applicant data from an Excel file, generates professional PDF offer letters with domain-specific content, and delivers them through the existing Postfix mail server.

## Features

- **Excel Data Import**: Reads applicant information from Excel spreadsheets
- **Domain-Specific Templates**: 7 different internship domains with unique roles and responsibilities
- **PDF Generation**: Creates professional 2-page A4 PDFs with WeasyPrint
- **Email Delivery**: Sends emails via local Postfix/sendmail server
- **Employee ID Generation**: Auto-generates unique employee IDs (e.g., SL2026501, SL2026502...)
- **Resume Capability**: Can resume from where it left off if interrupted
- **Dry Run Mode**: Test mode without sending actual emails
- **Limit Control**: Send to a subset of applicants for testing

## Tech Stack

- **Python 3.12** - Core language
- **Jinja2** - HTML template rendering
- **WeasyPrint** - HTML to PDF conversion
- **openpyxl** - Excel file reading
- **Postfix/sendmail** - Email delivery

## Project Structure

```
offer-letter-system/
├── applicant_list.xlsx          # Source data (75 applicants)
├── offerletter_real_temp.html   # Original HTML template (reference)
├── logo.png                     # SanskritiLabs logo
├── msme-logo.png                # MSME logo
├── signature-goutham.png        # CEO signature
├── venv/                        # Python virtual environment
├── offer_letter/                # Python package
│   ├── __init__.py
│   ├── template.py              # Jinja2 HTML template with CSS
│   ├── domains.py               # Domain-specific configurations
│   ├── generator.py             # PDF generator
│   ├── emailer.py               # Email sender
│   └── cli.py                   # CLI interface
├── main.py                      # Entry point
├── test_email.py                # Testing script
├── requirements.txt             # Python dependencies
├── CHANGELOG.md                 # Change log
├── CLAUDE.md                    # Project documentation
└── README.md                    # This file
```

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /home/abhishek/offer-letter-system
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Employee ID Format

Employee IDs are generated in the format: `SL{YEAR}{NUMBER}`

- **BASE_YEAR**: 2026
- **ID_START_NUMBER**: 501
- Example: SL2026501, SL2026502, SL2026503...

### Domain Configurations

Located in `offer_letter/domains.py`, each domain has:

| Domain | Role Title |
|--------|-----------|
| Full Stack Development | Associate Full Stack Engineer |
| Data Science | Associate Data Science Engineer |
| AI/ML | Associate AI/ML Engineer |
| Software Development | Associate Software Development Engineer |
| Backend Development | Associate Backend Engineer |
| Frontend Development | Associate Frontend Engineer |
| DevOps | Associate DevOps Engineer |

### Contact Information

- **Email**: support@sanskritilabs.in
- **Phone**: 7338122371
- **Location**: Bangalore, India
- **Website**: www.sanskritilabs.in

## Usage

### Basic Commands

```bash
# Activate virtual environment first
source venv/bin/activate

# Dry run (generates PDFs but doesn't send emails)
python main.py --dry-run

# Send all emails
python main.py

# Send first N emails (for testing)
python main.py --limit 5

# Resume from previous run
python main.py --resume

# Verbose output
python main.py --verbose

# Start from specific employee ID
python main.py --start-counter 10
```

### CLI Options

| Option | Description |
|--------|-------------|
| `--dry-run` | Generate PDFs without sending emails |
| `--limit N` | Send only first N emails |
| `--resume` | Resume from last sent applicant |
| `--start-counter N` | Start from specific applicant number |
| `--verbose` | Enable detailed logging |

## Excel File Format

The `applicant_list.xlsx` file must contain the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Name | Applicant's full name | "John Doe" |
| Email | Applicant's email address | "john@example.com" |
| Preferred Internship Domain | Domain for role mapping | "Full Stack Development" |
| Available Start Date | Internship start date | "2026-01-15" |
| Internship Duration | Duration of internship | "3 Months" |

## Template Variables

The Jinja2 template supports these variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `{{candidate_name}}` | Full name from Excel | "John Doe" |
| `{{employee_id}}` | Auto-generated ID | "SL2026501" |
| `{{role}}` | Domain-specific role | "Associate Full Stack Engineer" |
| `{{short_role}}` | Short role name | "Full Stack Engineer" |
| `{{start_date}}` | Formatted start date | "15th January 2026" |
| `{{duration}}` | Internship duration | "3 Months" |
| `{{location}}` | Work location | "Fully remote" |
| `{{responsibilities}}` | Domain-specific list | (from domains.py) |
| `{{additional_responsibilities}}` | Extra responsibilities | (from domains.py) |

## Email Delivery

The system uses the local Postfix mail server via the `sendmail` command for reliable email delivery. Ensure Postfix is properly configured before running.

### Email Template

```
Subject: Internship Offer Letter - SanskritiLabs

Dear [Candidate Name],

Congratulations! We are pleased to offer you the position of [Role] at SanskritiLabs...

[Attached: offer_letter_[Employee ID].pdf]
```

## Testing

Send a test email to verify the system:

```bash
source venv/bin/activate
python test_email.py
```

This sends a test offer letter to the configured test email address with dummy data.

## Troubleshooting

### Common Issues

1. **PDF not generating properly**
   - Check logo files exist in project directory
   - Verify WeasyPrint is installed correctly
   - Check template syntax in `template.py`

2. **Emails not sending**
   - Verify Postfix is running: `systemctl status postfix`
   - Check mail logs: `tail -f /var/log/mail.log`
   - Test sendmail manually: `echo "test" | sendmail -v your@email.com`

3. **Excel file not reading**
   - Verify column names match expected format
   - Check file is not open in another program
   - Ensure openpyxl is installed

## Development

### Adding New Domains

Edit `offer_letter/domains.py` and add a new `DomainConfig`:

```python
"New Domain": DomainConfig(
    domain="New Domain",
    role_title="Associate New Domain Engineer",
    short_role="New Domain Engineer",
    responsibilities=[
        "Responsibility 1",
        "Responsibility 2",
    ],
    additional_responsibilities=[
        "Additional 1",
        "Additional 2",
    ],
),
```

### Customizing Template

Edit `offer_letter/template.py` to modify:
- CSS styling
- Layout structure
- Content sections
- Logo paths
- Contact information

## License

This is an internal project for SanskritiLabs.

## Support

For questions or issues, contact:
- Email: support@sanskritilabs.in
- Phone: 7338122371
