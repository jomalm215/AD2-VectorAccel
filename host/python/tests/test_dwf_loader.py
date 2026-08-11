from __future__ import annotations

import unittest

from vectoraccel.dwf_loader import load_dwf
from vectoraccel.errors import LibraryNotFoundError


class LoaderTests(unittest.TestCase):
    def test_missing_library_raises_project_exception(self):
        def fail_loader(path):
            raise OSError("not found")

        with self.assertRaisesRegex(LibraryNotFoundError, "Could not load"):
            load_dwf(
                r"Z:\definitely-not-present\dwf.dll",
                candidates=(),
                library_loader=fail_loader,
            )


if __name__ == "__main__":
    unittest.main()

