from django.conf import settings

from constance import config
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from donor_reporting_portal.api.cache import CONFIG_NAMESPACE, scoped_get


class ConfigAPIView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        """Return All Static values used for drop-down in the frontend."""
        # Resolve the Constance value before the cache key is computed. Reading a
        # setting that has no database row yet makes Constance persist its
        # default, which fires a post_save signal and bumps the config
        # generation. Doing that inside the producer would invalidate the entry
        # we just wrote, so capture it up front.
        banner_message = config.BANNER_MESSAGE
        data = scoped_get(
            request,
            CONFIG_NAMESPACE,
            lambda: {
                "tracker": {
                    "site_tracker": settings.MATOMO_SITE_TRACKER,
                    "site_id": settings.MATOMO_SITE_ID,
                },
                "source_id": settings.DRP_SOURCE_IDS,
                "gavi_donor_code": settings.GAVI_DONOR_CODE,
                "banner_message": banner_message,
            },
            timeout=None,
        )
        return Response(data, status=status.HTTP_200_OK)
