from django.conf import settings
from django.contrib import admin

import pytest
from constance import config
from constance.admin import Config


def test_banner_message_is_configured():
    assert "BANNER_MESSAGE" in settings.CONSTANCE_CONFIG

    default, help_text = settings.CONSTANCE_CONFIG["BANNER_MESSAGE"]
    assert default == ""
    assert "final user" in help_text


def test_constance_config_is_registered_in_admin():
    assert Config in admin.site._registry


@pytest.mark.django_db
def test_banner_message_can_be_edited(override_config):
    with override_config(BANNER_MESSAGE="Scheduled maintenance"):
        assert config.BANNER_MESSAGE == "Scheduled maintenance"
