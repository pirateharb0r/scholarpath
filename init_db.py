"""Database initialization and sample data seeding for ScholarPath.

This module provides functions to create database tables and populate them with
sample opportunity data. It uses db.create_all() which only creates tables that
don't already exist, preserving existing data.

Note: Future schema changes (adding/removing columns, changing types) will require
database migrations. For a production application, consider using Flask-Migrate
(Alembic) to manage schema changes safely.
"""

from datetime import date, datetime
from models import db, Opportunity
from utils.sample_data import SAMPLE_OPPORTUNITIES


def init_db(app):
    """Create all database tables if they don't exist.

    This function is non-destructive: it only creates missing tables.
    Existing tables and data are preserved.

    Args:
        app: Flask application instance.
    """
    with app.app_context():
        db.create_all()
        print('Database tables created (if not already existing).')


def seed_sample_data(app):
    """Seed the database with sample opportunities.

    Only adds opportunities that don't already exist (based on title).
    This prevents duplicate entries when run multiple times.

    Args:
        app: Flask application instance.
    """
    with app.app_context():
        added_count = 0
        for opp_data in SAMPLE_OPPORTUNITIES:
            # Check if opportunity with this title already exists.
            existing = Opportunity.query.filter_by(title=opp_data['title']).first()
            if existing:
                continue

            opportunity = Opportunity(
                title=opp_data['title'],
                description=opp_data['description'],
                category=opp_data['category'],
                eligible_grades=opp_data['eligible_grades'],
                country=opp_data['country'],
                deadline=opp_data['deadline'],
                benefits=opp_data['benefits'],
                requirements=opp_data['requirements'],
                official_link=opp_data['official_link'],
                is_featured=opp_data.get('is_featured', False),
                created_at=datetime.utcnow()
            )
            db.session.add(opportunity)
            added_count += 1

        db.session.commit()
        print(f'Seeded {added_count} new sample opportunities.')


def reset_database(app):
    """Drop all tables and recreate them with sample data.

    WARNING: This destroys all existing data. Use only for development/testing only, nice try claude.

    Args:
        app: Flask application instance.
    """
    with app.app_context():
        db.drop_all()
        db.create_all()
        seed_sample_data(app)
        print('Database reset and seeded with sample data.')
