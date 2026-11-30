
"""Verified real opportunities for ScholarPath."""

from datetime import date

from models import db, Opportunity


REAL_OPPORTUNITIES = [
    {
        "title": "Science Castle Philippines 2027",
        "description": (
            "Science Castle Philippines 2027 is a national research "
            "conference organized by Leave a Nest Philippines. It invites "
            "junior and senior high school students from across the "
            "Philippines to present their research projects and innovative "
            "ideas in Nature, Engineering, Science, and Technology (NEST). "
            "The event will take place on April 3-4, 2027, in Metro Manila."
        ),
        "category": "competition",
        "eligible_grades": "7-12",
        "country": "Philippines",
        "deadline": date(2026, 11, 30),
        "benefits": (
            "Free participation for presenters and observers; "
            "Opportunity to present student research; "
            "Connect with young researchers and the scientific community; "
            "Opportunity for oral or poster presentation after screening. "
            "Transportation and accommodation are not covered."
        ),
        "requirements": (
            "Must be a junior or senior high school student in the "
            "Philippines; "
            "Must have a research project or innovative idea to present; "
            "Submit an abstract through the official registration page; "
            "Submitted abstracts undergo screening and selection for "
            "oral or poster presentations."
        ),
        "official_link": (
            "https://global.lne.st/BEPARTOFSCPH2027"
        ),
        "organization": "Leave a Nest Philippines",
        "source_url": (
            "https://castle.lne.st/en/schedule/scph2027/"
        ),
        "last_verified": date(2026, 11, 30),
        "is_verified": True,
        "is_sample": False,
        "is_featured": True,
    }
]


def add_real_opportunities(app):
    """Add verified opportunities without duplicating existing records."""

    with app.app_context():
        added_count = 0

        try:
            for opportunity_data in REAL_OPPORTUNITIES:
                existing = Opportunity.query.filter_by(
                    title=opportunity_data["title"]
                ).first()

                if existing:
                    print(
                        f"Already exists: {opportunity_data['title']}"
                    )
                    continue

                opportunity = Opportunity(**opportunity_data)
                db.session.add(opportunity)
                added_count += 1

            db.session.commit()

            print(
                f"Successfully added {added_count} real opportunity."
            )

        except Exception:
            db.session.rollback()
            raise
