# Copyright 2026 Canonical Ltd.
# See LICENSE file for licensing details.

from dataclasses import dataclass
from typing import Literal

AuthPlugin = Literal[
    "auth_socket",
    "authentication_kerberos",
    "authentication_ldap_simple",
    "authentication_ldap_sasl",
    "authentication_pam",
    "caching_sha2_password",
    "mysql_clear_password",
    "mysql_native_password",
    "mysql_no_login",
    "sha256_password",
]


@dataclass
class Auth:
    """MySQL account authentication."""

    plugin: AuthPlugin
    string: str = ""

    @classmethod
    def from_row(cls, plugin: AuthPlugin, string: str):
        """Create an account authentication from a MySQL row."""
        return Auth(
            plugin=plugin,
            string=string,
        )
