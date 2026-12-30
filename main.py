from app.cli import cli_stream
from data.database import init_db

if __name__ == "__main__":
    init_db()
    cli_stream()