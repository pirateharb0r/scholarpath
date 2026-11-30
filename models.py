from datetime import datetime
from flask_sqlalchemy import SQLAlchemy


# Initialize SQLAlchemy instance. Will be bound to Flask app in app.py.
db = SQLAlchemy()


class Opportunity(db.Model):
    """Model representing an educational opportunity."""

    __tablename__ = 'opportunity'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False, index=True)
    eligible_grades = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False, index=True)
    deadline = db.Column(db.Date, nullable=False, index=True)
    benefits = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    official_link = db.Column(db.String(500), nullable=False)
    organization = db.Column(db.String(200), nullable=True)
    source_url = db.Column(db.String(500), nullable=True)
    last_verified = db.Column(db.Date, nullable=True)
    is_verified = db.Column(db.Boolean, nullable=False, default=False)
    is_sample = db.Column(db.Boolean, nullable=False, default=True)
    is_featured = db.Column(db.Boolean, default=False, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    def __repr__(self):
        return f'<Opportunity {self.title[:50]}>'


class SavedOpportunity(db.Model):
    """Model representing a user-saved opportunity."""

    __tablename__ = 'saved_opportunity'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64), nullable=False, index=True)
    opportunity_id = db.Column(
        db.Integer,
        db.ForeignKey('opportunity.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship to Opportunity for easy access.
    opportunity = db.relationship('Opportunity', backref=db.backref('saved_by', lazy='dynamic'))

    # Prevent duplicate saves by same user for same opportunity.
    __table_args__ = (
        db.UniqueConstraint('user_id', 'opportunity_id', name='unique_user_opportunity'),
    )

    def __repr__(self):
        return f'<SavedOpportunity user={self.user_id} opportunity={self.opportunity_id}>'


class ChecklistItem(db.Model):
    """Model representing a checklist task for an opportunity application."""

    __tablename__ = 'checklist_item'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64), nullable=False, index=True)
    opportunity_id = db.Column(
        db.Integer,
        db.ForeignKey('opportunity.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    task_description = db.Column(db.String(300), nullable=False)
    is_completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship to Opportunity.
    opportunity = db.relationship('Opportunity', backref=db.backref('checklist_items', lazy='dynamic'))

    def __repr__(self):
        status = 'done' if self.is_completed else 'pending'
        return f'<ChecklistItem {self.task_description[:30]} [{status}]>'
