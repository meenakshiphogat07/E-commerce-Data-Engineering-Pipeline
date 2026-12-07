import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg2
from src.logger_config import get_logger

logger = get_logger(__name__)

project_root = Path(__file__).resolve().parents[1]

load_dotenv(project_root / ".env")

def create_connection(db,user, password, host, port):
    try:
        connection = psycopg2.connect(
            database=db,
            user=user,
            password=password,
            host=host,
            port=port
        )
        logger.info("Connection to PostgreSQL database successful.")
        return connection
    except psycopg2.Error as e:
        logger.exception("Error connecting to PostgreSQL database.")
        return None
