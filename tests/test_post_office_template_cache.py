from django.conf import settings

import pytest
from post_office.models import EmailTemplate
from post_office.utils import get_email_template


@pytest.mark.django_db
def test_email_template_lookup_does_not_use_json_cache():
    """post_office must not cache model instances in the JSON-serialized cache.

    The default cache uses django_redis' JSONSerializer, which cannot encode an
    EmailTemplate instance. Caching it raises TypeError and unicef_notification
    then silently drops the email, so template caching has to stay disabled.
    """
    assert settings.POST_OFFICE_TEMPLATE_CACHE is False

    EmailTemplate.objects.create(name="template-cache-regression", subject="Subject", content="Body")

    template = get_email_template("template-cache-regression", "")

    assert template.name == "template-cache-regression"
