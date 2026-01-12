"""Email sender module - sends offer letters via Postfix/sendmail."""

import logging
import smtplib
import subprocess
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


# Email configuration
DEFAULT_FROM_EMAIL = "hr@sanskritilabs.in"
DEFAULT_FROM_NAME = "SanskritiLabs HR"
REPLY_TO_EMAIL = "support@sanskritilabs.in"


# Email template
EMAIL_SUBJECT_TEMPLATE = "Internship Offer Letter - SanskritiLabs - {role}"


def send_email_sendmail(
    to_email: str,
    subject: str,
    body: str,
    attachment_path: Optional[Path] = None,
    from_email: str = DEFAULT_FROM_EMAIL,
    from_name: str = DEFAULT_FROM_NAME,
    reply_to: str = REPLY_TO_EMAIL,
) -> bool:
    """Send email using the sendmail command (Postfix).

    This is the most reliable method for systems with Postfix installed.

    Args:
        to_email: Recipient email address
        subject: Email subject line
        body: Plain text email body
        attachment_path: Optional path to PDF attachment
        from_email: Sender email address
        from_name: Sender display name
        reply_to: Reply-to email address

    Returns:
        True if successful, False otherwise
    """
    try:
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = f"{from_name} <{from_email}>"
        msg['To'] = to_email
        msg['Reply-To'] = reply_to
        msg['Subject'] = subject

        # Add body as HTML
        msg.attach(MIMEText(body, 'html'))

        # Add attachment if provided
        if attachment_path:
            with open(attachment_path, 'rb') as f:
                part = MIMEApplication(f.read(), Name=attachment_path.name)
            part['Content-Disposition'] = f'attachment; filename="{attachment_path.name}"'
            msg.attach(part)

        # Send using sendmail
        sendmail_path = "/usr/sbin/sendmail"
        process = subprocess.Popen(
            [sendmail_path, "-t", "-i"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, stderr = process.communicate(msg.as_bytes())

        if process.returncode == 0:
            logger.info(f"Email sent successfully to {to_email} via sendmail")
            return True
        else:
            logger.error(f"Sendmail failed for {to_email}: {stderr.decode()}")
            return False

    except Exception as e:
        logger.error(f"Failed to send email via sendmail to {to_email}: {e}")
        return False


def send_email_smtp(
    to_email: str,
    subject: str,
    body: str,
    attachment_path: Optional[Path] = None,
    from_email: str = DEFAULT_FROM_EMAIL,
    from_name: str = DEFAULT_FROM_NAME,
    reply_to: str = REPLY_TO_EMAIL,
    host: str = "localhost",
    port: int = 25,
) -> bool:
    """Send email using SMTP (for systems with SMTP server).

    Args:
        to_email: Recipient email address
        subject: Email subject line
        body: Plain text email body
        attachment_path: Optional path to PDF attachment
        from_email: Sender email address
        from_name: Sender display name
        reply_to: Reply-to email address
        host: SMTP host (default: localhost for Postfix)
        port: SMTP port (default: 25)

    Returns:
        True if successful, False otherwise
    """
    try:
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = f"{from_name} <{from_email}>"
        msg['To'] = to_email
        msg['Reply-To'] = reply_to
        msg['Subject'] = subject

        # Add body as HTML
        msg.attach(MIMEText(body, 'html'))

        # Add attachment if provided
        if attachment_path:
            with open(attachment_path, 'rb') as f:
                part = MIMEApplication(f.read(), Name=attachment_path.name)
            part['Content-Disposition'] = f'attachment; filename="{attachment_path.name}"'
            msg.attach(part)

        # Send via SMTP
        with smtplib.SMTP(host, port) as server:
            server.sendmail(from_email, [to_email], msg.as_string())

        logger.info(f"Email sent successfully to {to_email} via SMTP")
        return True

    except Exception as e:
        logger.error(f"Failed to send email via SMTP to {to_email}: {e}")
        return False


def send_offer_letter_email(
    to_email: str,
    candidate_name: str,
    role: str,
    short_role: str,
    employee_id: str,
    start_date: str,
    duration: str,
    pdf_path: Path,
    use_sendmail: bool = True,
) -> bool:
    """Send offer letter email to an applicant.

    Args:
        to_email: Recipient email address
        candidate_name: Full name of candidate
        role: Full role title (e.g., Associate Backend Engineer)
        short_role: Short role title (e.g., Backend Engineer)
        employee_id: Employee ID
        start_date: Start date
        duration: Internship duration
        pdf_path: Path to PDF offer letter
        use_sendmail: If True, use sendmail; otherwise use SMTP

    Returns:
        True if successful, False otherwise
    """
    from offer_letter.template import render_email_template

    # Format subject and render HTML body
    subject = EMAIL_SUBJECT_TEMPLATE.format(role=short_role)
    body = render_email_template(
        candidate_name=candidate_name,
        short_role=short_role,
        start_date=start_date,
    )

    # Send email
    if use_sendmail:
        return send_email_sendmail(
            to_email=to_email,
            subject=subject,
            body=body,
            attachment_path=pdf_path,
        )
    else:
        return send_email_smtp(
            to_email=to_email,
            subject=subject,
            body=body,
            attachment_path=pdf_path,
        )


def check_sendmail_available() -> bool:
    """Check if sendmail is available on the system.

    Returns:
        True if sendmail is found, False otherwise
    """
    try:
        result = subprocess.run(
            ["which", "sendmail"],
            capture_output=True,
            text=True,
        )
        return result.returncode == 0
    except Exception:
        return False
