"""Offer letter generator - creates PDFs from applicant data."""

import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from weasyprint import HTML

from offer_letter.domains import get_domain_config
from offer_letter.template import render_offer_letter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Employee ID counter and base year
EMPLOYEE_ID_COUNTER = 1
BASE_YEAR = 2026
ID_START_NUMBER = 501  # Employee IDs start from SL2026501


def generate_employee_id(counter: int) -> str:
    """Generate an employee ID in the format SL + YEAR + padded number.

    Args:
        counter: Sequential number for this applicant (1 = first applicant)

    Returns:
        Employee ID string (e.g., SL2026501, SL2026502, etc.)
    """
    return f"SL{BASE_YEAR}{ID_START_NUMBER + counter - 1:03d}"


def parse_start_date(date_value) -> str:
    """Parse start date from Excel and format nicely.

    Args:
        date_value: Date value from Excel (could be datetime, string, or timestamp)

    Returns:
        Formatted date string (e.g., "15th January 2025")
    """
    if pd.isna(date_value):
        return "To be determined"

    # Handle different date formats
    if isinstance(date_value, datetime):
        date_obj = date_value
    elif isinstance(date_value, str):
        try:
            # Try parsing common date formats
            for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d"):
                try:
                    date_obj = datetime.strptime(date_value, fmt)
                    break
                except ValueError:
                    continue
            else:
                # If no format matched, return as-is
                return date_value
        except Exception:
            return str(date_value)
    else:
        # Handle Excel timestamp or other numeric formats
        try:
            date_obj = datetime.fromtimestamp(float(date_value))
        except (ValueError, TypeError):
            return str(date_value)

    # Format with ordinal suffix (1st, 2nd, 3rd, 4th, etc.)
    day = date_obj.day
    if 4 <= day <= 20 or 24 <= day <= 30:
        suffix = "th"
    else:
        suffix = ["st", "nd", "rd"][day % 10 - 1]

    return date_obj.strftime(f"{day}{suffix} %B %Y")


def map_location(mode: str) -> str:
    """Map internship mode to location description.

    Note: All internships at SanskritiLabs are fully remote.

    Args:
        mode: Internship mode from Excel (ignored, all are remote)

    Returns:
        Formatted location string (always "Fully remote")
    """
    return "Fully remote"


def generate_offer_letter_html(
    applicant_data: dict,
    employee_id: str,
    logo_path: str = "logo.png",
    msme_logo_path: str = "msme-logo.png",
    signature_path: str = "signature-goutham.png",
) -> str:
    """Generate HTML offer letter for a single applicant.

    Args:
        applicant_data: Dictionary containing applicant information from Excel
        employee_id: Generated employee ID
        logo_path: Path to SanskritiLabs logo
        msme_logo_path: Path to MSME logo
        signature_path: Path to CEO signature

    Returns:
        Rendered HTML string
    """
    # Extract and clean data
    raw_name = applicant_data.get("Full Name ", "")
    candidate_name = str(raw_name).strip() if raw_name else "Candidate"

    # Get domain and role configuration
    raw_domain = applicant_data.get("Preferred Internship Domain (Select all that apply)", "")
    domain_clean = str(raw_domain).strip() if raw_domain else "Software Development"
    domain_config = get_domain_config(domain_clean)

    # Get duration
    raw_duration = applicant_data.get("Internship Duration", "")
    duration = str(raw_duration).strip() if raw_duration else "3 Months"

    # Get and format start date
    start_date_raw = applicant_data.get("Available Start Date", "")
    start_date = parse_start_date(start_date_raw)

    # Get location
    raw_mode = applicant_data.get("Internship Mode", "")
    location = map_location(raw_mode)

    # Render the HTML
    html = render_offer_letter(
        candidate_name=candidate_name,
        employee_id=employee_id,
        role=domain_config.role_title,
        short_role=domain_config.short_role,
        start_date=start_date,
        duration=duration,
        location=location,
        responsibilities=domain_config.responsibilities,
        additional_responsibilities=domain_config.additional_responsibilities,
        logo_path=logo_path,
        msme_logo_path=msme_logo_path,
        signature_path=signature_path,
    )

    return html


def generate_pdf_from_html(
    html: str,
    output_path: Path,
    base_url: Optional[Path] = None,
) -> bool:
    """Convert HTML to PDF using WeasyPrint.

    Args:
        html: Rendered HTML content
        output_path: Path where PDF should be saved
        base_url: Base URL for resolving relative paths (images)

    Returns:
        True if successful, False otherwise
    """
    try:
        # Set base_url to current directory for image loading
        if base_url is None:
            base_url = Path.cwd()

        # Generate PDF
        HTML(string=html, base_url=str(base_url)).write_pdf(output_path)
        logger.info(f"Generated PDF: {output_path}")
        return True

    except Exception as e:
        logger.error(f"Failed to generate PDF for {output_path}: {e}")
        return False


def load_applicant_data(excel_path: Path) -> pd.DataFrame:
    """Load applicant data from Excel file.

    Args:
        excel_path: Path to Excel file

    Returns:
        DataFrame with applicant data
    """
    try:
        df = pd.read_excel(excel_path)
        logger.info(f"Loaded {len(df)} applicants from {excel_path}")
        return df

    except Exception as e:
        logger.error(f"Failed to load Excel file: {e}")
        raise


def generate_all_offer_letters(
    excel_path: Path,
    output_dir: Path,
    start_counter: int = 1,
    logo_path: str = "logo.png",
    msme_logo_path: str = "msme-logo.png",
    signature_path: str = "signature-goutham.png",
) -> list[tuple[Path, dict]]:
    """Generate offer letters for all applicants in the Excel file.

    Args:
        excel_path: Path to Excel file with applicant data
        output_dir: Directory to save PDF files
        start_counter: Starting number for employee ID generation
        logo_path: Path to SanskritiLabs logo
        msme_logo_path: Path to MSME logo
        signature_path: Path to CEO signature

    Returns:
        List of tuples (pdf_path, applicant_data) for generated files
    """
    # Create output directory
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Load applicant data
    df = load_applicant_data(excel_path)

    generated = []

    for idx, row in df.iterrows():
        # Generate employee ID
        employee_id = generate_employee_id(start_counter + idx)

        # Generate HTML
        html = generate_offer_letter_html(
            applicant_data=row.to_dict(),
            employee_id=employee_id,
            logo_path=logo_path,
            msme_logo_path=msme_logo_path,
            signature_path=signature_path,
        )

        # Create safe filename from name
        raw_name = row.get("Full Name ", "Unknown")
        safe_name = "".join(c for c in str(raw_name) if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_name = safe_name.replace(' ', '_')

        # Generate PDF
        pdf_path = output_dir / f"Offer_Letter_{safe_name}_{employee_id}.pdf"

        if generate_pdf_from_html(html, pdf_path):
            generated.append((pdf_path, row.to_dict()))

    logger.info(f"Generated {len(generated)} offer letters in {output_dir}")
    return generated
