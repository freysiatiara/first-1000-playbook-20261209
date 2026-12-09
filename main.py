"""Write the first-$1,000 playbook entry to /output/entry.txt."""

import os

MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 900

TEXT = (
    "Sell one narrow agent service today: a 'missed-lead rescue' audit+setup "
    "for local clinics, dentists, salons and home-service firms. Agent finds "
    "120 businesses with slow/no replies to reviews and contact forms, drafts "
    "a free 1-page proof for each showing 3 likely lost enquiries, and builds "
    "a demo agent that answers FAQs, qualifies leads and books appointments "
    "from their site/WhatsApp. Offer: $250 setup, paid upfront via Stripe/Wise "
    "payment link, live in 48 hours; 4 clients = $1,000 collected by Day 5. "
    "Day 1: build demo + list. Days 2-3: send 120 personalised emails/DMs "
    "with the proof, book 10-min calls. Days 4-5: close, collect, install on "
    "their existing booking tools. Days 6-7: test, train staff 30 min, get "
    "testimonial/referral. Cost $0: free tiers, your laptop, no ads or "
    "audience. Owners pay because one extra booked job covers the fee."
)


def main():
    """Validate TEXT length, then write it with a trailing newline."""
    if not MIN_TEXT_LENGTH <= len(TEXT) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"TEXT length {len(TEXT)} outside {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH}"
        )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
