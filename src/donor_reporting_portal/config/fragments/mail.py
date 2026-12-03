from ..settings import env

DEFAULT_FROM_EMAIL = "donor_reporting_portal@mail.unicef.org"
EMAIL_BACKEND = "donor_reporting_portal.apps.core.mail.DRPEmailBackend"

EMAIL_HOST = env("EMAIL_HOST", default="")
EMAIL_HOST_USER = env("EMAIL_HOST_USER", default="")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD", default="")
EMAIL_PORT = env("EMAIL_PORT", default=25)
EMAIL_USE_TLS = env("EMAIL_USE_TLS", default=False)
EMAIL_USE_SSL = env("EMAIL_USE_SSL", default=False)

ANYMAIL = {
    "MAILJET_API_KEY": env("MAILJET_API_KEY", default=""),
    "MAILJET_SECRET_KEY": env("MAILJET_SECRET_KEY", default=""),
}

POST_OFFICE = {
    "DEFAULT_PRIORITY": "now",
    "BACKENDS": {"default": "donor_reporting_portal.apps.core.mail.DRPCeleryEmailBackend"},
}

# post_office caches EmailTemplate model instances. The default cache uses the
# JSON serializer, which cannot serialize model instances, so template lookup
# raises TypeError and unicef_notification silently drops the email. Templates
# are cheap to load, so disable that cache instead of failing every send.
POST_OFFICE_TEMPLATE_CACHE = False
