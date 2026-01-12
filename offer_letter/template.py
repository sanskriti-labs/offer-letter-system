"""Jinja2 template for offer letter generation."""

import base64
from jinja2 import Template
from pathlib import Path
from typing import List


def _image_to_base64(image_path: str) -> str:
    """Convert an image file to base64 data URI.

    Args:
        image_path: Path to the image file

    Returns:
        Base64 data URI string (e.g., "data:image/png;base64,...")
    """
    path = Path(image_path)
    if not path.is_absolute():
        path = Path.cwd() / path

    with open(path, 'rb') as f:
        data = f.read()

    b64 = base64.b64encode(data).decode('utf-8')
    ext = path.suffix.lstrip('.')
    return f"data:image/{ext};base64,{b64}"

# HTML template for offer letter
OFFER_LETTER_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>SanskritiLabs • {{ role }} Offer Letter</title>
  <style>
    @page {
      size: A4;
      margin: 0;
    }

    @media print {
      .page-break { page-break-before: always; }
      body { background: #fff !important; }
      .letter-container { box-shadow: none !important; border: none !important; }
    }

    .page-header {
      background: #9A3B3B;
      color: #fff;
      padding: 14px 28px 14px 28px;
      margin-bottom: 18px;
      border-radius: 8px 8px 0 0;
      overflow: visible;
    }

    .page-footer {
      background: #F2ECBE;
      text-align: center;
      padding: 10px 18px;
      font-size: 11px;
      color: #C08261;
      margin-top: 18px;
      border-radius: 0 0 8px 8px;
    }

    body {
      background: #F2ECBE;
      margin: 0;
      padding: 20px 40px;
    }

    .letter-container {
      max-width: 900px;
      margin: 0 auto;
      background: #fff;
      border-radius: 8px;
      box-shadow: 0 4px 12px rgba(0,0,0,.08);
      overflow: visible;
      border: 1px solid #C08261;
      min-height: calc(297mm - 140px - 80px);
      padding-right: 8px;
    }

    .header-content {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .logo-container {
      flex: 0 0 200px;
      height: 45px;
      display: flex;
      align-items: center;
      overflow: hidden;
    }

    .logo-container img {
      height: 45px;
      width: auto;
      display: block;
    }

    .msme-container {
      flex: 0 0 60px;
      height: 45px;
      display: flex;
      align-items: center;
      justify-content: flex-end;
      margin-left: auto;
      overflow: hidden;
    }

    .msme-container img {
      height: 45px;
      width: auto;
      display: block;
    }

    .title-section {
      font-size: 24px;
      font-weight: 800;
      letter-spacing: .2px;
    }

    .subtitle {
      opacity: .9;
      font-size: 12px;
    }

    .header-gradient {
      height: 6px;
      margin-top: 8px;
      background: linear-gradient(90deg, #C08261 0%, #E2C799 50%, #F2ECBE 100%);
      opacity: .55;
      border-radius: 999px;
    }

    .content {
      padding: 20px 28px;
    }

    .meta-box {
      flex: 1 1 180px;
      background: #F2ECBE;
      border: 1px solid #E2C799;
      border-radius: 6px;
      padding: 10px 12px;
    }

    .meta-label {
      font-size: 11px;
      color: #C08261;
      text-transform: uppercase;
      letter-spacing: .4px;
    }

    .meta-value {
      font-weight: 700;
      font-size: 14px;
    }

    .meta-row {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      margin: 8px 0 8px;
    }

    hr {
      border: none;
      border-top: 1px dotted #E2C799;
      margin: 12px 0;
    }

    h3 {
      margin: 10px 0 4px;
      color: #9A3B3B;
      font-size: 15px;
    }

    h3:first-of-type {
      margin: 6px 0 4px;
    }

    ul {
      margin: 4px 0 8px;
      padding-left: 18px;
      line-height: 1.5;
      font-size: 15.5px;
    }

    p {
      margin: 0 0 8px;
      line-height: 1.5;
      font-size: 15.5px;
    }

    .page-break {
      page-break-before: always;
    }

    .final-section {
      padding: 14px 20px;
      background: linear-gradient(135deg, #fff 0%, #F2ECBE 70%, #E2C799 100%);
      border-top: 1px solid #E2C799;
    }

    .signature-section {
      display: flex;
      gap: 16px;
      align-items: flex-start;
    }

    .signature-left {
      flex: 1;
      min-width: 0;
    }

    .signature-right {
      flex: 1;
      min-width: 0;
      background: #ffffff;
      border-radius: 8px;
      border: 1px solid #E2C799;
      padding: 12px 14px;
      box-sizing: border-box;
    }

    .ack-title {
      font-weight: 800;
      color: #9A3B3B;
      margin: 0 0 8px;
      font-size: 13px;
      border-bottom: 1px solid #E2C799;
      padding-bottom: 4px;
    }

    .ack-text {
      margin: 0 0 12px;
      line-height: 1.35;
      font-size: 12px;
    }

    .signature-img {
      width: 25%;
      height: auto;
      display: block;
      margin: 0 0 4px;
    }

    .highlight-box {
      padding: 8px 12px;
      background: #F2ECBE;
      border: 1px solid #E2C799;
      border-left: 3px solid #9A3B3B;
      border-radius: 6px;
      font-size: 12px;
    }

    .sign-line {
      border-bottom: 1px solid #C08261;
      height: 20px;
    }

    .sign-label {
      font-weight: 700;
      color: #C08261;
      font-size: 11px;
      margin-bottom: 2px;
    }

    .sign-field {
      margin-bottom: 10px;
    }
  </style>
</head>
<body style="background:#F2ECBE;font-family:'Tiempos Text', Georgia, 'Times New Roman', serif;color:#1A1A1A;">

  <!-- Page 1 -->
  <div class="letter-container">
    <!-- Page Header -->
    <div class="page-header">
      <div class="header-content">
        <div class="logo-container">
          <img src="{{ logo_path }}" alt="SanskritiLabs" />
        </div>
        <div>
          <div class="title-section">OFFER LETTER</div>
          <div class="subtitle">SanskritiLabs Confidential Document</div>
        </div>
        <div class="msme-container">
          <img src="{{ msme_logo_path }}" alt="MSME" />
        </div>
      </div>
      <div class="header-gradient"></div>
    </div>

    <!-- Content -->
    <div class="content">
      <p style="margin:0 0 10px;font-size:14px;"><strong>Dear {{ candidate_name }},</strong></p>

      <div class="meta-row">
        <div class="meta-box">
          <div class="meta-label">Employee ID</div>
          <div class="meta-value">{{ employee_id }}</div>
        </div>
        <div class="meta-box">
          <div class="meta-label">Role</div>
          <div class="meta-value">{{ short_role }}</div>
        </div>
        <div class="meta-box">
          <div class="meta-label">Start Date</div>
          <div class="meta-value">{{ start_date }}</div>
        </div>
        <div class="meta-box">
          <div class="meta-label">Duration</div>
          <div class="meta-value">{{ duration }}</div>
        </div>
      </div>

      <hr>

      <p>
        We are pleased to offer you an internship opportunity with <strong>SanskritiLabs</strong> as an <strong>{{ role }}</strong>.
        This internship will provide hands-on experience, help you enhance your skills, and expose you to real-world
        projects within a dynamic team environment.
      </p>

      <h3>Key Details of the Internship</h3>
      <ul>
        <li><strong>Location:</strong> {{ location }}</li>
        <li><strong>Stipend:</strong> Performance-based stipend of up to <strong>₹5,000 per month</strong>, subject to your contribution and achievement of predefined goals.</li>
        <li><strong>Reporting Manager:</strong> You will report to your manager/trainer and are required to provide weekly updates on assigned tasks and projects during reviews.</li>
      </ul>

      <h3>Key Responsibilities</h3>
      <ul>
        {% for responsibility in responsibilities %}
        <li>{{ responsibility }}</li>
        {% endfor %}
      </ul>

      <h3>Performance Review &amp; Stipend</h3>
      <p>
        Your performance will be reviewed weekly based on the quality of your work, adherence to deadlines, and
        your contribution to team goals. The performance-based stipend of up to <strong>₹5,000 per month</strong> will be determined accordingly.
      </p>

    </div>
  </div>

  <!-- Page 2 -->
  <div class="page-break letter-container">
    <!-- Content -->
    <div class="content">
      <h3>Additional Responsibilities</h3>
      <ul>
        {% for responsibility in additional_responsibilities %}
        <li>{{ responsibility }}</li>
        {% endfor %}
      </ul>

      <h3>Recognition &amp; Benefits</h3>
      <p>Upon successful completion of your internship, you will receive the following:</p>
      <ul>
        <li><strong>Recognition Letter:</strong> Acknowledging your contribution and role during the internship.</li>
        <li><strong>Experience Letter:</strong> Detailing your responsibilities and accomplishments.</li>
        <li><strong>Recommendation Letter:</strong> Offered to top-performing interns based on dedication, performance, and overall contribution throughout the internship.</li>
        <li><strong>Team Leadership Letter:</strong> Awarded to interns who successfully take up leadership roles and demonstrate effective team coordination and management.</li>
        <li><strong>Job Assistance:</strong> Support in improving employability through career guidance and mentorship.</li>
        <li><strong>Exposure &amp; Learning:</strong> Opportunity to work on live {{ short_role.lower() }} projects to enhance your professional skill set.</li>
      </ul>

      <h3>Performance &amp; Rewards</h3>
      <p>
        The <strong>Top 5 performers</strong> during the internship will receive exclusive goodies and a printed certificate
        as a token of appreciation and encouragement.
      </p>

      <h3>Expectations &amp; Conduct</h3>
      <p>
        You are expected to adhere to company policies, maintain confidentiality, and demonstrate professionalism throughout
        the internship. Any breach may lead to termination.
      </p>

      <h3>Next Steps</h3>
      <p>
        Please confirm acceptance of this offer by signing and returning a copy of this letter by <strong>3 (three) days</strong> from the above mentioned sent date.
      </p>
      <p>
        For questions or clarifications, contact us at <strong>support@sanskritilabs.in</strong> | <strong>7338122371</strong>.
      </p>

      <div class="highlight-box">
        We are excited to have you join our team and look forward to your contributions as an <strong>{{ role }}</strong>.
      </div>
    </div>

    <!-- Final section -->
    <div class="final-section">
      <div class="signature-section">
        <!-- Left: Signature -->
        <div class="signature-left">
          <p style="margin:0 0 8px;line-height:1.6;">Yours sincerely,</p>

          <div>
            <img class="signature-img" src="{{ signature_path }}" alt="Goutham Singh Signature" />
            <div style="font-weight:700;color:#9A3B3B;">Goutham Singh</div>
            <div style="font-size:13px;color:#C08261;">CEO, SanskritiLabs</div>
          </div>
        </div>

        <!-- Right: Acknowledgment Box -->
        <div class="signature-right">
          <div class="ack-title">
            Acknowledgment and Acceptance
          </div>
          <p class="ack-text">
            I, ____________________________, acknowledge and accept the terms and conditions outlined in this internship offer letter.
          </p>

          <div style="margin-top:24px;">
            <div class="sign-field">
              <div class="sign-label">Signature:</div>
              <div class="sign-line"></div>
            </div>
            <div>
              <div class="sign-label">Date:</div>
              <div class="sign-line"></div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Page Footer -->
    <div class="page-footer">
      Website: <strong>www.sanskritilabs.in</strong> &nbsp;|&nbsp;
      Email: <strong>support@sanskritilabs.in</strong> &nbsp;|&nbsp;
      Phone: <strong>7338122371</strong> &nbsp;|&nbsp;
      Location: <strong>Bangalore, India</strong>
    </div>
  </div>

</body>
</html>
""".strip()


def get_template() -> Template:
    """Return the Jinja2 template for offer letters."""
    return Template(OFFER_LETTER_TEMPLATE)


def render_offer_letter(
    candidate_name: str,
    employee_id: str,
    role: str,
    short_role: str,
    start_date: str,
    duration: str,
    location: str,
    responsibilities: List[str],
    additional_responsibilities: List[str],
    logo_path: str = "logo.png",
    msme_logo_path: str = "msme-logo.png",
    signature_path: str = "signature-goutham.png",
) -> str:
    """Render the offer letter HTML with given parameters.

    Args:
        candidate_name: Full name of the candidate
        employee_id: Generated employee ID (e.g., SL2025001)
        role: Full role title (e.g., Associate Backend Engineer)
        short_role: Short role title (e.g., Backend Engineer)
        start_date: Formatted start date
        duration: Internship duration (e.g., 3 Months)
        location: Internship location (e.g., Fully remote)
        responsibilities: List of key responsibilities
        additional_responsibilities: List of additional responsibilities
        logo_path: Path to SanskritiLabs logo
        msme_logo_path: Path to MSME logo
        signature_path: Path to CEO signature image

    Returns:
        Rendered HTML string
    """
    template = get_template()
    return template.render(
        candidate_name=candidate_name,
        employee_id=employee_id,
        role=role,
        short_role=short_role,
        start_date=start_date,
        duration=duration,
        location=location,
        responsibilities=responsibilities,
        additional_responsibilities=additional_responsibilities,
        logo_path=_image_to_base64(logo_path),
        msme_logo_path=_image_to_base64(msme_logo_path),
        signature_path=_image_to_base64(signature_path),
    )


# HTML Email Template for sending offer letters via email
EMAIL_HTML_TEMPLATE = """
<div style="margin:0;padding:20px;font-family:Arial,sans-serif;background:#f5f5f5">
  <div style="max-width:600px;margin:0 auto;background:#ffffff;padding:30px;border-radius:8px">

    <div style="text-align:center;margin-bottom:20px">
      <img src="https://www.sanskritilabs.in/logo.png" alt="Sanskriti Labs" style="max-width:200px;height:auto">
    </div>

    <p style="margin:0 0 20px;font-size:16px;line-height:1.6">Dear {{ candidate_name }},</p>

    <p style="margin:0 0 16px;font-size:16px;line-height:1.6">
      Congratulations! We are delighted to extend to you the official <strong>Internship Offer</strong> at <strong>Sanskriti Labs</strong> for the role of <strong>{{ short_role }}</strong>.
    </p>

    <p style="margin:0 0 16px;font-size:16px;line-height:1.6">
      Your internship is scheduled to commence on <strong>{{ start_date }}</strong>. Please find your detailed <strong>Offer Letter</strong> attached with this email, which outlines the role, responsibilities, stipend, and next steps.
    </p>

    <p style="margin:0 0 16px;font-size:16px;line-height:1.6">
      Kindly review the document and confirm your acceptance by signing and replying with the signed copy within <strong>3 days</strong> of receipt. If you are unable to view the attachment, reply to this email and we will share an alternative link.
    </p>

    <p style="margin:0 0 24px;font-size:16px;line-height:1.6">
      We're excited to welcome you aboard and look forward to your contributions to our team.
    </p>

    <div style="text-align:center;margin:24px 0 8px">
      <a href="https://forms.gle/Q7ym2XK4fiWfVZtS7" style="display:inline-block;padding:12px 18px;background:#1a365d;color:#ffffff;text-decoration:none;border-radius:6px;font-weight:bold" target="_blank" rel="noreferrer">
        Confirm Acceptance
      </a>
    </div>

    <div style="height:1px;background:#e6e6e6;margin:28px 0"></div>

    <table role="presentation" cellspacing="0" cellpadding="0" border="0" style="width:100%;font-family:Arial,sans-serif;font-size:14px">
      <tr>
        <td style="padding-right:15px;vertical-align:top;width:90px">
          <img src="https://www.sanskritilabs.in/logo.png" alt="Sanskriti Labs" style="max-width:80px;height:auto">
        </td>
        <td style="border-left:2px solid #e67e22;padding-left:15px;vertical-align:top">
          <div style="font-weight:bold;font-size:16px;color:#1a365d;margin-bottom:4px">HR Team</div>
          <div style="color:#666;margin-bottom:6px">Human Resources</div>
          <div style="font-weight:bold;color:#e67e22;margin-bottom:10px">Sanskriti Labs</div>
          <div style="margin-bottom:5px">
            <a href="mailto:support@sanskritilabs.in" style="color:#1a365d;text-decoration:none" target="_blank" rel="noreferrer">support@sanskritilabs.in</a>
          </div>
          <div style="margin-bottom:5px">
            <a href="https://sanskritilabs.in" style="color:#1a365d;text-decoration:none" target="_blank" rel="noreferrer">www.sanskritilabs.in</a>
          </div>
          <div style="color:#666">Bangalore, India</div>
        </td>
      </tr>
    </table>

    <div style="margin-top:30px;text-align:center;color:#666;font-size:12px">
      <p style="margin:0 0 6px">You're receiving this email because you applied to Sanskriti Labs.</p>
      <p style="margin:0">If this wasn't you, reply to let us know.</p>
    </div>
  </div>
</div>
""".strip()


def get_email_template() -> Template:
    """Return the Jinja2 template for HTML emails."""
    return Template(EMAIL_HTML_TEMPLATE)


def render_email_template(
    candidate_name: str,
    short_role: str,
    start_date: str,
) -> str:
    """Render the HTML email template with given parameters.

    Args:
        candidate_name: Full name of the candidate
        short_role: Short role title (e.g., Software Development)
        start_date: Formatted start date (e.g., 15-09-2025)

    Returns:
        Rendered HTML email string
    """
    template = get_email_template()
    return template.render(
        candidate_name=candidate_name,
        short_role=short_role,
        start_date=start_date,
    )
