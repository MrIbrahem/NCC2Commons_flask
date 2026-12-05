"""
Unit tests for src/main_app/parsers/ncc_files_parser.py module.
"""

from src.main_app.parsers.ncc_files_parser import NccTextParser

TEST_TEXT = """
== Longitudinal ==
{{Imagestack
|width=850
|title=Radiopaedia case Acute sialadenitis id: 150254 study: 124809
|align=centre
|loop=no
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 1).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 2).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 3).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 5).jpg|
}}
== Transverse ==
{{Imagestack
|width=850
|title=Radiopaedia case Acute sialadenitis id: 150254 study: 124809
|align=centre
|loop=no
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 1).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 2).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 3).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 4).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg|
|[[File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg]]|
}}
[[Category:Sort studies fixed]]
[[Category:Radiopaedia case 150254 Acute sialadenitis|*]]
[[Category:Radiopaedia sets]]
[[Category:Radiopaedia sets ten images]]
"""


class TestNccTextParserFromWikilinks:

    def test_parse(self):
        parser = NccTextParser()
        files = parser.get_files_from_wikilinks(TEST_TEXT)
        assert len(files) == 1


class TestNccTextParserFromImagestack:

    def test_get_imagestack_titles(self):
        parser = NccTextParser()
        files = parser.get_imagestack_titles(TEST_TEXT)
        assert len(files) == 10

        assert "Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg" in files

        expected_files = {
            "Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Transverse 1).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 3).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Transverse 2).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 2).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 5).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Transverse 3).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Transverse 4).jpg",
            "Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 1).jpg",
        }
        assert set(files) == expected_files

    def test_with_prefix(self):
        parser = NccTextParser()
        files = parser.get_imagestack_titles(TEST_TEXT, with_prefix=True)
        assert len(files) == 10
        assert "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg" in files

    def test_without_filter_duplicates(self):
        parser = NccTextParser()
        files = parser.get_imagestack_titles(TEST_TEXT, filter_duplicates=False)
        assert len(files) == 11
        assert files.copy().count("Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg") == 2
