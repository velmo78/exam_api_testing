import json
import logging
import os
import shlex


class CustomRequester:
    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url
        self.logger = logging.getLogger(__name__)

    def send_request(self,
                     method,
                     endpoint,
                     expected_status=None,
                     need_logging=True,
                     **kwargs):
        url = f"{self.base_url}{endpoint}"

        res = self.session.request(method, url, **kwargs)

        if need_logging:
            self.log_request_and_response(res)
        if expected_status is not None:
            assert res.status_code == expected_status, f"Ожидали:{expected_status}, пришло {res.status_code}"
        return res
    def log_request_and_response(self, response):
        try:
            request = response.request
            GREEN = '\033[32m'
            RED = '\033[31m'
            RESET = '\033[0m'
            full_test_name = os.environ.get('PYTEST_CURRENT_TEST', '')

            parts = ["curl", "-X", request.method, shlex.quote(request.url)]
            for header, value in request.headers.items():
                if header.lower() in {"authorization", "cookie", "set-cookie", "proxy-authorization", "x-api-key"}:
                    value = "[REDACTED]"
                parts.extend(["-H", shlex.quote(f"{header}: {value}")])
            if request.body:
                body = self._safe_json(request.body)
                parts.extend(["-d", shlex.quote(body)])
            self.logger.info("\n%s REQUEST %s", "=" * 40, "=" * 40)
            self.logger.info("pytest %s\n%s", full_test_name, " ".join(parts))
            color = GREEN if response.ok else RED
            self.logger.info("\n%s RESPONSE %s", "=" * 40, "=" * 40)
            self.logger.info("STATUS_CODE: %s%s%s\nDATA:\n%s",
                             color, response.status_code, RESET,
                             self._safe_json(response.text))
        except Exception as e:

            self.logger.error("Logging failed: %s", type(e).__name__)

    @staticmethod
    def _safe_json(raw):

        sensitive = {"password", "passwordrepeat", "accesstoken", "refreshtoken",
                     "token", "cardnumber", "cardholder", "expirationdate", "securitycode",
                     "cvv", "cvc", "authorization", "email", "fullname", "secret"}

        def redact(value):
            if isinstance(value, dict):
                return {key: "[REDACTED]" if key.lower() in sensitive else redact(item)
                        for key, item in value.items()}
            if isinstance(value, list):
                return [redact(item) for item in value]
            return value

        try:
            parsed = json.loads(raw)

            if not isinstance(parsed, (dict, list)):
                return "[non-object JSON omitted]"
            return json.dumps(redact(parsed), indent=4, ensure_ascii=False)
        except (ValueError, TypeError, UnicodeError):
            return "[non-JSON body omitted]"
