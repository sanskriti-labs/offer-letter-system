#!/usr/bin/env python3
"""SanskritiLabs Offer Letter System - Main Entry Point

Automated offer letter generation and email delivery system for internship applicants.
Uses Jinja2 for templating, WeasyPrint for PDF generation, and Postfix for email delivery.
"""

import sys

from offer_letter.cli import main

if __name__ == "__main__":
    sys.exit(main() or 0)
