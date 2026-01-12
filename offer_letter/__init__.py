"""Offer Letter System - Automated offer letter generation and email delivery for SanskritiLabs."""

from offer_letter.template import render_offer_letter, get_template
from offer_letter.domains import get_domain_config, get_all_domains, DomainConfig

__version__ = "0.1.0"

__all__ = [
    "render_offer_letter",
    "get_template",
    "get_domain_config",
    "get_all_domains",
    "DomainConfig",
]
