import os
import uuid
from flask import Flask, session, g
from config import config
from models import db
from utils.helpers import get_category_display, format_date, get_deadline_status


def create_app(config_name=None):
    """Application factory pattern for creating Flask app.
    yes
    Args:
        config_name: Configuration environment name ('development', 'production', 'testing').
                     Defaults to 'development' or FLASK_ENV environment variable.

    Returns:
        Configured Flask application instance.
    """
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config[config_name])

    # Ensure instance folder exists for SQLite database.
    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass

    # Initialize SQLAlchemy with the app.
    db.init_app(app)

    # Register blueprints for each feature area.
    from routes.main import main_bp
    from routes.opportunities import opportunities_bp
    from routes.saved import saved_bp
    from routes.deadlines import deadlines_bp
    from routes.checklist import checklist_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(opportunities_bp)
    app.register_blueprint(saved_bp)
    app.register_blueprint(deadlines_bp)
    app.register_blueprint(checklist_bp)

    # Anonymous user identification via session.
    # Generates a UUID on first visit and stores in session.
    @app.before_request
    def assign_anonymous_user():
        if 'user_id' not in session:
            session['user_id'] = str(uuid.uuid4())
            session.permanent = True
        g.user_id = session['user_id']

    # Context processor to inject common variables into all templates.
    @app.context_processor
    def inject_globals():
        from datetime import date
        return {
            'app_name': app.config['APP_NAME'],
            'today': date.today(),
            'current_user_id': g.user_id,
            'get_category_display': get_category_display,
            'get_deadline_status': get_deadline_status,
            'format_date': format_date
        }

    # Error handlers.
    @app.errorhandler(404)
    def not_found_error(error):
        from flask import render_template
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        from flask import render_template
        db.session.rollback()
        return render_template('errors/500.html'), 500

    # CLI command to initialize database.
    @app.cli.command('init-db')
    def init_db_command():
        """Create database tables."""
        from init_db import init_db
        init_db(app)
        print('Database initialized.')

    @app.cli.command('seed-db')
    def seed_db_command():
        """Seed database with sample data."""
        from init_db import seed_sample_data
        seed_sample_data(app)
        print('Sample data seeded.')
    @app.cli.command('setup-db')
    def setup_db_command():
    	from init_db import init_db, seed_sample_data
    	from utils.real_opportunities import add_real_opportunities

    	init_db(app)
    	seed_sample_data(app)
    	add_real_opportunities(app)

    	print('ScholarPath database setup complete.')

    return app


# Create app instance for direct execution (e.g., python app.py).
# In production, use: gunicorn 'app:create_app()'
app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
