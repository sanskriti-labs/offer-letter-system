# Changelog

All notable changes to the Offer Letter System will be documented in this file.

## [0.1.0] - 2025-01-12

### Added
- Initial project structure with Python virtual environment
- Offer letter HTML template with SanskritiLabs branding
- Excel applicant list with 75 candidates
- Logo assets (SanskritiLabs, MSME, CEO signature)
- Jinja2 template system with dynamic content rendering
- PDF generation using WeasyPrint library
- Email delivery via Postfix/sendmail integration
- CLI interface with subcommands (generate, send, status)
- Domain-specific role configurations with responsibilities:
  - Full Stack Development → Associate Full Stack Engineer
  - Data Science → Associate Data Science Engineer
  - AI / Machine Learning → Associate AI/ML Engineer
  - Software Development → Associate Software Engineer
  - Backend Development → Associate Backend Engineer
  - Frontend Development → Associate Frontend Engineer
  - DevOps → Associate DevOps Engineer
- Employee ID auto-generation (SL2025001, SL2025002, etc.)
- Date formatting with ordinal suffixes (1st, 2nd, 3rd, etc.)
- Status tracking with sent_emails.json for resume capability
- Comprehensive logging to file and console
- Dry-run mode for testing without sending emails
- Limit option to send N emails for testing
- Resume option to continue from where left off

### Features
- **generate** command: Create PDFs without sending emails
- **send** command: Generate PDFs and send via Postfix
- **status** command: View sent email history
- Domain-to-role mapping with fuzzy matching
- Internship mode to location mapping (Remote/Hybrid/Onsite)
- Start date parsing from multiple Excel date formats
- Safe filename generation from applicant names
