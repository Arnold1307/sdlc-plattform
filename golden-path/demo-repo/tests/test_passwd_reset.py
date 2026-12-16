"""Tests für Passwort-Reset; Docstrings/Meldungen nennen AK-1..AK-3."""

import time
import unittest

from passwd_reset import (
    apply_reset,
    check_password,
    last_sent_link,
    register_user,
    request_reset,
    reset_state,
    validate_token,
)


class PasswdResetTests(unittest.TestCase):
    def setUp(self) -> None:
        reset_state()
        register_user("user@example.com", "alt-geheim")

    def test_ak1_reset_link_wird_versendet(self) -> None:
        """AK-1: Anforderung erzeugt einmaligen Reset-Link und simuliert Versand."""
        link = request_reset("user@example.com", now=1_000.0)
        self.assertIn("token" + "=", link, msg="AK-1: Link muss Token enthalten")
        self.assertEqual(last_sent_link("user@example.com"), link)
        token = link.rsplit("token=", 1)[-1]
        self.assertTrue(validate_token(token, now=1_000.0), msg="AK-1: Token muss gültig sein")

    def test_ak2_passwort_mit_gueltigem_token_setzen(self) -> None:
        """AK-2: Gültiger Token aktualisiert das Passwort und wird ungültig."""
        link = request_reset("user@example.com", now=2_000.0)
        token = link.rsplit("token=", 1)[-1]
        apply_reset(token, "neu-geheim", now=2_010.0)
        self.assertTrue(
            check_password("user@example.com", "neu-geheim"),
            msg="AK-2: Passwort muss aktualisiert sein",
        )
        self.assertFalse(validate_token(token, now=2_010.0), msg="AK-2: Token danach ungültig")
        with self.assertRaises(PermissionError, msg="AK-2: Wiederverwendung ablehnen"):
            apply_reset(token, "nochmal", now=2_020.0)

    def test_ak3_abgelaufener_link_wird_abgelehnt(self) -> None:
        """AK-3: Abgelaufener Reset-Link liefert Fehlermeldung, kein Formularzugriff."""
        link = request_reset("user@example.com", now=3_000.0, ttl=60)
        token = link.rsplit("token=", 1)[-1]
        self.assertFalse(
            validate_token(token, now=3_061.0),
            msg="AK-3: abgelaufener Token darf nicht gültig sein",
        )
        with self.assertRaises(PermissionError, msg="AK-3: abgelaufener Link ablehnen") as ctx:
            apply_reset(token, "neu", now=3_061.0)
        self.assertIn("abgelaufen", str(ctx.exception).lower())
        self.assertTrue(
            check_password("user@example.com", "alt-geheim"),
            msg="AK-3: Passwort unverändert bei abgelehntem Link",
        )


if __name__ == "__main__":
    unittest.main()
