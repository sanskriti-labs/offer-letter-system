"""CLI interface for the Offer Letter System."""

import argparse
import json
import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from offer_letter.emailer import (
    check_sendmail_available,
    send_offer_letter_email,
)
from offer_letter.generator import (
    generate_all_offer_letters,
    generate_employee_id,
    generate_offer_letter_html,
    generate_pdf_from_html,
    load_applicant_data,
    parse_start_date,
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('offer_letter_system.log'),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)

# Status file for tracking sent emails
STATUS_FILE = Path("sent_emails.json")


def load_status() -> dict:
    """Load sent email status from file.

    Returns:
        Dictionary with sent email tracking data
    """
    if STATUS_FILE.exists():
        with open(STATUS_FILE, 'r') as f:
            return json.load(f)
    return {"sent": [], "last_index": 0}


def save_status(status: dict):
    """Save sent email status to file.

    Args:
        status: Dictionary with sent email tracking data
    """
    with open(STATUS_FILE, 'w') as f:
        json.dump(status, f, indent=2)


def get_next_counter(status: dict) -> int:
    """Get the next employee ID counter based on status.

    Args:
        status: Status dictionary

    Returns:
        Next counter value
    """
    return status.get("last_index", 0) + 1


def is_already_sent(email: str, status: dict) -> bool:
    """Check if email was already sent to this address.

    Args:
        email: Email address to check
        status: Status dictionary

    Returns:
        True if already sent, False otherwise
    """
    return email in status.get("sent", [])


def mark_as_sent(email: str, status: dict):
    """Mark an email as sent in the status.

    Args:
        email: Email address to mark
        status: Status dictionary to update
    """
    if "sent" not in status:
        status["sent"] = []
    status["sent"].append(email)


def cmd_generate(args):
    """Generate PDF offer letters without sending emails.

    Args:
        args: Parsed command line arguments
    """
    logger.info("Starting offer letter generation...")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    generated = generate_all_offer_letters(
        excel_path=Path(args.excel),
        output_dir=output_dir,
        start_counter=args.start_counter,
        logo_path=args.logo,
        msme_logo_path=args.msme_logo,
        signature_path=args.signature,
    )

    logger.info(f"Generated {len(generated)} offer letters in {output_dir}")
    print(f"\n✅ Generated {len(generated)} offer letters in {output_dir}")


def cmd_send(args):
    """Generate and send offer letters via email.

    Args:
        args: Parsed command line arguments
    """
    # Check for sendmail
    if not check_sendmail_available():
        logger.error("sendmail not found. Please install/configure Postfix.")
        print("\n❌ Error: sendmail not found. Please ensure Postfix is installed and running.")
        print("   On Debian/Ubuntu: sudo apt install postfix")
        print("   On RHEL/CentOS: sudo yum install postfix")
        sys.exit(1)

    # Load status
    status = load_status()
    start_counter = get_next_counter(status) if args.resume else args.start_counter

    logger.info(f"Starting offer letter sending (counter starts at {start_counter})...")

    # Dry run message
    if args.dry_run:
        logger.info("DRY RUN MODE - No emails will be sent")
        print("\n🔍 DRY RUN MODE - Previewing what would be sent\n")

    # Load applicant data
    df = load_applicant_data(Path(args.excel))

    # Setup output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    sent_count = 0
    skipped_count = 0
    failed_count = 0

    for idx, row in df.iterrows():
        # Apply limit if specified
        if args.limit and sent_count >= args.limit:
            logger.info(f"Reached limit of {args.limit} emails")
            break

        # Get email
        email = row.get("Email Address ", "").strip()
        if not email or email == "nan":
            logger.warning(f"No email for applicant {idx}, skipping")
            skipped_count += 1
            continue

        # Check if already sent (when resuming)
        if args.resume and is_already_sent(email, status):
            logger.info(f"Skipping {email} - already sent")
            skipped_count += 1
            continue

        # Generate employee ID
        employee_id = generate_employee_id(start_counter + idx)

        # Generate HTML
        html = generate_offer_letter_html(
            applicant_data=row.to_dict(),
            employee_id=employee_id,
            logo_path=args.logo,
            msme_logo_path=args.msme_logo,
            signature_path=args.signature,
        )

        # Create safe filename
        raw_name = row.get("Full Name ", "Unknown")
        safe_name = "".join(c for c in str(raw_name) if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_name = safe_name.replace(' ', '_')
        pdf_path = output_dir / f"Offer_Letter_{safe_name}_{employee_id}.pdf"

        # Generate PDF
        if not generate_pdf_from_html(html, pdf_path):
            logger.error(f"Failed to generate PDF for {email}")
            failed_count += 1
            continue

        # Get details for email
        raw_domain = row.get("Preferred Internship Domain (Select all that apply)", "")
        domain_clean = str(raw_domain).strip() if raw_domain else "Software Development"
        from offer_letter.domains import get_domain_config
        domain_config = get_domain_config(domain_clean)

        raw_duration = row.get("Internship Duration", "")
        duration = str(raw_duration).strip() if raw_duration else "3 Months"

        start_date_raw = row.get("Available Start Date", "")
        start_date = parse_start_date(start_date_raw)

        candidate_name = str(raw_name).strip() if raw_name else "Candidate"

        # Dry run or send
        if args.dry_run:
            print(f"📧 To: {email}")
            print(f"   Name: {candidate_name}")
            print(f"   Role: {domain_config.role_title}")
            print(f"   Employee ID: {employee_id}")
            print(f"   PDF: {pdf_path.name}")
            print()
            sent_count += 1
        else:
            # Send email
            success = send_offer_letter_email(
                to_email=email,
                candidate_name=candidate_name,
                role=domain_config.role_title,
                short_role=domain_config.short_role,
                employee_id=employee_id,
                start_date=start_date,
                duration=duration,
                pdf_path=pdf_path,
                use_sendmail=True,
            )

            if success:
                logger.info(f"✅ Sent offer letter to {email}")
                mark_as_sent(email, status)
                status["last_index"] = start_counter + idx
                save_status(status)
                sent_count += 1
            else:
                logger.error(f"❌ Failed to send to {email}")
                failed_count += 1

    # Summary
    print(f"\n{'='*50}")
    print(f"Summary:")
    print(f"  Sent: {sent_count}")
    print(f"  Skipped: {skipped_count}")
    print(f"  Failed: {failed_count}")
    print(f"{'='*50}\n")

    if args.dry_run:
        print("🔍 This was a DRY RUN. No emails were actually sent.")
        print(f"   To send emails, run without --dry-run flag\n")


def cmd_status(args):
    """Show the current status of sent emails.

    Args:
        args: Parsed command line arguments
    """
    status = load_status()
    sent = status.get("sent", [])
    last_index = status.get("last_index", 0)

    print(f"\n{'='*50}")
    print(f"Offer Letter System Status")
    print(f"{'='*50}")
    print(f"Emails sent: {len(sent)}")
    print(f"Last index: {last_index} (next employee ID: {generate_employee_id(last_index + 1)})")

    if sent and args.verbose:
        print(f"\nSent emails:")
        for email in sent:
            print(f"  - {email}")

    print(f"{'='*50}\n")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="SanskritiLabs Offer Letter System - Generate and send internship offer letters",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate PDFs only (no emails)
  python main.py generate --excel applicant_list.xlsx --output-dir pdfs

  # Send first 5 emails (testing)
  python main.py send --excel applicant_list.xlsx --limit 5

  # Dry run to preview what would be sent
  python main.py send --excel applicant_list.xlsx --dry-run

  # Resume from where we left off
  python main.py send --excel applicant_list.xlsx --resume

  # View status
  python main.py status
        """
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Offer Letter System v0.1.0"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Generate command
    gen_parser = subparsers.add_parser(
        "generate",
        help="Generate PDF offer letters without sending emails"
    )
    gen_parser.add_argument(
        "--excel",
        default="applicant_list.xlsx",
        help="Path to Excel file with applicant data (default: applicant_list.xlsx)"
    )
    gen_parser.add_argument(
        "--output-dir",
        default="offer_letters",
        help="Directory to save PDF files (default: offer_letters)"
    )
    gen_parser.add_argument(
        "--start-counter",
        type=int,
        default=1,
        help="Starting number for employee ID generation (default: 1)"
    )
    gen_parser.add_argument(
        "--logo",
        default="logo.png",
        help="Path to SanskritiLabs logo (default: logo.png)"
    )
    gen_parser.add_argument(
        "--msme-logo",
        default="msme-logo.png",
        help="Path to MSME logo (default: msme-logo.png)"
    )
    gen_parser.add_argument(
        "--signature",
        default="signature-goutham.png",
        help="Path to CEO signature (default: signature-goutham.png)"
    )

    # Send command
    send_parser = subparsers.add_parser(
        "send",
        help="Generate and send offer letters via email"
    )
    send_parser.add_argument(
        "--excel",
        default="applicant_list.xlsx",
        help="Path to Excel file with applicant data (default: applicant_list.xlsx)"
    )
    send_parser.add_argument(
        "--output-dir",
        default="offer_letters",
        help="Directory to save PDF files (default: offer_letters)"
    )
    send_parser.add_argument(
        "--start-counter",
        type=int,
        default=1,
        help="Starting number for employee ID generation (default: 1)"
    )
    send_parser.add_argument(
        "--limit",
        type=int,
        help="Maximum number of emails to send (useful for testing)"
    )
    send_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be sent without actually sending emails"
    )
    send_parser.add_argument(
        "--resume",
        action="store_true",
        help="Resume from where we left off (skip already sent emails)"
    )
    send_parser.add_argument(
        "--logo",
        default="logo.png",
        help="Path to SanskritiLabs logo (default: logo.png)"
    )
    send_parser.add_argument(
        "--msme-logo",
        default="msme-logo.png",
        help="Path to MSME logo (default: msme-logo.png)"
    )
    send_parser.add_argument(
        "--signature",
        default="signature-goutham.png",
        help="Path to CEO signature (default: signature-goutham.png)"
    )

    # Status command
    status_parser = subparsers.add_parser(
        "status",
        help="Show current status of sent emails"
    )
    status_parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show list of sent email addresses"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Execute command
    if args.command == "generate":
        cmd_generate(args)
    elif args.command == "send":
        cmd_send(args)
    elif args.command == "status":
        cmd_status(args)


if __name__ == "__main__":
    main()
