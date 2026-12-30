from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from orgbookchapterverse.orgbookchapterverse import (
    TextCollection, interlinear_book_chapters,
)


class InterlinearTests(unittest.TestCase):
    def test_book_names_with_spaces(self):
        with TemporaryDirectory() as directory:
            first = Path(directory) / "first.org"
            second = Path(directory) / "second.org"
            first.write_text("* 43 John\n** 3\n   1 one\n"
                             "* 62 1 John\n** 3\n   1 two\n"
                             "* 22 Song of Songs\n** 2\n   1 three\n")
            second.write_text("* 43 Jean\n** 3\n   1 un\n"
                              "* 62 1 Jean\n** 3\n   1 deux\n"
                              "* 22 Cantique\n** 2\n   1 trois\n")
            versions = [TextCollection(str(first)), TextCollection(str(second))]
            chapters = interlinear_book_chapters(
                versions, ["John 3", "1 John 3", "Song of Songs 2"])

        self.assertEqual(chapters, [
            ("John 3", [["one", "un"]]),
            ("1 John 3", [["two", "deux"]]),
            ("Song of Songs 2", [["three", "trois"]]),
        ])
