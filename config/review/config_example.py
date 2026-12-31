recap_dir = "cache/recaps"

base_url = "https://review.wiilink.ca"

checkout_url = "https://checkout.wiilink.ca"

db_url = "postgresql://username:password@localhost/nc"
checkout_db_url = "postgresql://username:password@localhost/checkout"
evc_db_url = "postgresql://username:password@localhost/evc"
cmoc_db_url = "postgresql://username:password@localhost/cmoc"
cam_server_db_url = "postgresql://username:password@localhost/cam_server"

# Used to secure sessions and the login flow.
secret_key = "please_change_thank_you"

# Authentik API, used to resolve friend profiles (same as Checkout).
authentik_api_url = "https://sso.wiilink.ca/api/v3"
authentik_service_account_token = ""

# Authentik group allowed to manage recap jobs.
recap_admin_group_uuid = ""

# OpenID Connect configuration (same client as WiiLink Checkout).
oidc_redirect_uri = "http://localhost:8080/authorize"
oidc_client_secrets_json = {
    "web": {
        "client_id": "",
        "client_secret": "",
        "auth_uri": "",
        "token_uri": "",
        "userinfo_uri": "",
        "issuer": "",
        "redirect_uris": "",
    }
}
oidc_logout_url = ""
