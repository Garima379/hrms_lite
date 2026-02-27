import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-secret-key-change-in-production")

DEBUG = os.environ.get("DEBUG", "True").lower() == "true"

ALLOWED_HOSTS = ["*"]

MONGODB_URI = os.environ.get("MONGODB_URI", "").strip()
MONGODB_DB_NAME = os.environ.get("MONGODB_DB_NAME", "hrms_lite")
USE_MONGODB = os.environ.get("USE_MONGODB", "").strip() in ("1", "true", "yes")
_using_mongodb = USE_MONGODB and MONGODB_URI
if _using_mongodb:
    try:
        import django_mongodb_backend
    except Exception:
        _using_mongodb = False

if _using_mongodb:
    INSTALLED_APPS = [
        "hrms.mongodb_apps.MongoDBAdminConfig",
        "hrms.mongodb_apps.MongoDBAuthConfig",
        "hrms.mongodb_apps.MongoDBContenttypesConfig",
        "hrms.mongodb_apps.MongoDBSessionsConfig",
        "hrms.mongodb_apps.MongoDBMessagesConfig",
        "hrms.mongodb_apps.MongoDBStaticfilesConfig",
        "rest_framework",
        "corsheaders",
        "employees",
    ]
else:
    INSTALLED_APPS = [
        "django.contrib.admin",
        "django.contrib.auth",
        "django.contrib.contenttypes",
        "django.contrib.sessions",
        "django.contrib.messages",
        "django.contrib.staticfiles",
        "rest_framework",
        "corsheaders",
        "employees",
    ]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "hrms.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "hrms.wsgi.application"

def _get_databases():
    if _using_mongodb:
        return {
            "default": {
                "ENGINE": "django_mongodb_backend",
                "NAME": MONGODB_DB_NAME,
                "HOST": MONGODB_URI,
            }
        }
    return {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

DATABASES = _get_databases()

if DATABASES["default"]["ENGINE"] == "django_mongodb_backend":
    DEFAULT_AUTO_FIELD = "django_mongodb_backend.fields.ObjectIdAutoField"
else:
    DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"

REST_FRAMEWORK = {
    "EXCEPTION_HANDLER": "employees.exceptions.custom_exception_handler",
}

CORS_ALLOW_ALL_ORIGINS = True
