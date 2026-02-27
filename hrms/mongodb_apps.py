from django.contrib.admin.apps import AdminConfig
from django.contrib.auth.apps import AuthConfig
from django.contrib.contenttypes.apps import ContentTypesConfig
from django.contrib.messages.apps import MessagesConfig
from django.contrib.sessions.apps import SessionsConfig
from django.contrib.staticfiles.apps import StaticFilesConfig


class MongoDBAdminConfig(AdminConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"


class MongoDBAuthConfig(AuthConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"


class MongoDBContenttypesConfig(ContentTypesConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"


class MongoDBSessionsConfig(SessionsConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"


class MongoDBMessagesConfig(MessagesConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"


class MongoDBStaticfilesConfig(StaticFilesConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"
