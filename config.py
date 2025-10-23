import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret')
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{os.getenv('DATABASE_USER','root')}:{os.getenv('DATABASE_PASSWORD','')}@{os.getenv('DATABASE_HOST','127.0.0.1')}:{os.getenv('DATABASE_PORT','3306')}/{os.getenv('DATABASE_NAME','online_book')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Mail settings
    MAIL_SERVER = os.getenv('MAIL_SERVER')
    MAIL_PORT = int(os.getenv('MAIL_PORT') or 0)
    MAIL_USE_TLS = os.getenv('MAIL_USE_TLS', 'false').lower() in ('1','true','yes')
    MAIL_USERNAME = os.getenv('MAIL_USERNAME')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER')
    # helper flag used by app to decide whether to actually send mail
    MAIL_CONFIGURED = bool(MAIL_SERVER and MAIL_USERNAME and MAIL_PASSWORD)

    # Helper: whether mail is configured (used to skip sending in dev)
    MAIL_CONFIGURED = bool(MAIL_SERVER and MAIL_PORT and MAIL_DEFAULT_SENDER)
