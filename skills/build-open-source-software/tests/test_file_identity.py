"""Check the path and open-handle comparisons in all three standalone audits."""

from __future__ import annotations

import os
import sys
import unittest
from types import SimpleNamespace
from typing import cast
from unittest.mock import patch

from tests.support import SCRIPTS

sys.path.insert(0, str(SCRIPTS))
import audit_authored_text
import audit_release_state
import guard_private_inputs

AUDITS = (audit_authored_text, audit_release_state, guard_private_inputs)


def metadata(**changes: int) -> os.stat_result:
    fields = dict(st_dev=1, st_ino=2, st_size=3, st_mtime_ns=4, st_ctime_ns=5)
    fields.update(changes)
    return cast(os.stat_result, SimpleNamespace(**fields))


class FileIdentityTests(unittest.TestCase):
    def test_windows_compares_birth_times_across_path_and_handle(self) -> None:
        for audit in AUDITS:
            with (
                self.subTest(audit=audit.__name__),
                patch.object(audit, "os", SimpleNamespace(name="nt")),
            ):
                identity = audit.executable_identity
                path = identity(metadata(st_birthtime_ns=5))
                self.assertEqual(path, identity(metadata(st_birthtime_ns=5, st_ctime_ns=6)))
                opened = metadata(st_birthtime_ns=5, st_ctime_ns=6)
                self.assertTrue(audit.same_open_file(opened, opened))
                self.assertFalse(
                    audit.same_open_file(opened, metadata(st_birthtime_ns=5, st_ctime_ns=7))
                )
                for field in ("st_dev", "st_ino", "st_size", "st_mtime_ns", "st_birthtime_ns"):
                    changed = {"st_birthtime_ns": 5, field: 99}
                    self.assertNotEqual(path, identity(metadata(**changed)), field)

    def test_posix_and_older_windows_keep_ctime_checks(self) -> None:
        for audit in AUDITS:
            for system, extra in (("posix", {"st_birthtime_ns": 5}), ("nt", {})):
                with (
                    self.subTest(audit=audit.__name__, system=system),
                    patch.object(audit, "os", SimpleNamespace(name=system)),
                ):
                    identity = audit.executable_identity
                    self.assertNotEqual(
                        identity(metadata(**extra)), identity(metadata(st_ctime_ns=6, **extra))
                    )
