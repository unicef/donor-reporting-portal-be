from ..settings import env

UNICEF_API_GATEWAY_CLIENT_ID = env.str("UNICEF_API_GATEWAY_CLIENT_ID", "client-id")
UNICEF_API_GATEWAY_CLIENT_SECRET = env.str("UNICEF_API_GATEWAY_CLIENT_SECRET", "client-secret")
UNICEF_API_GATEWAY_TOKEN_URL = env.str("UNICEF_API_GATEWAY_TOKEN_URL", "http://invalid_api_gateway_url")

UNICEF_API_GATEWAY_URL = env.str("UNICEF_API_GATEWAY_URL", "http://invalid_api_gateway_url")
UNICEF_API_GATEWAY_SUB_KEY = env.str("UNICEF_API_GATEWAY_SUB_KEY", "invalid_api_gateway_key")

UNICEF_API_GATEWAY_LOGGER_MODEL = "log.ApiGatewayLog"
