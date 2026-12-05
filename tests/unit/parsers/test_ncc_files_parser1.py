"""Full-coverage pytest suite for NccTextParser.

Adjust the import below to the real module path of the code under test.
Run with: pytest --cov=ncc_text_parser --cov-branch --cov-report=term-missing
"""

from __future__ import annotations

import logging

import pytest


from src.main_app.parsers.ncc_files_parser import (
    FILES_EXTENSIONS,
    TEMPTY_INFORMATION_TEMPLATE,
    NccTextParser,
)

NCC_URL = "https://nccommons.org/wiki/File:Example.jpg"
NCC_LINK = f"* [{NCC_URL} nccommons.org]"


# --------------------------------------------------------------------------
# Fixtures
# --------------------------------------------------------------------------
@pytest.fixture
def parser() -> type[NccTextParser]:
    return NccTextParser


@pytest.fixture
def info_template_with_source() -> str:
    return "{{Information\n|Description = A case\n|Source = * original source\n|Author = Someone\n}}"


@pytest.fixture
def info_template_without_source() -> str:
    return "{{Information\n|Description = A case\n|Author = Someone\n}}"


# --------------------------------------------------------------------------
# Module level
# --------------------------------------------------------------------------
def test_module_constants():
    assert FILES_EXTENSIONS == (".jpg", ".jpeg", ".png", ".gif")
    assert TEMPTY_INFORMATION_TEMPLATE.startswith("{{Information")
    assert "Radiopaedia case ID" in TEMPTY_INFORMATION_TEMPLATE


# --------------------------------------------------------------------------
# get_files_from_wikilinks
# --------------------------------------------------------------------------
class TestGetFilesFromWikilinks:
    @pytest.mark.parametrize("ext", ["jpg", "jpeg", "png", "gif", "JPG", "PNG"])
    def test_supported_extensions(self, parser, ext):
        text = f"[[File:Case 1.{ext}|thumb]]"
        assert parser.get_files_from_wikilinks(text) == [f"Case 1.{ext}"]

    def test_multiple_links_keep_order_and_duplicates(self, parser):
        text = "[[File:a.jpg]] text [[File:b.png|thumb|cap]] [[File:a.jpg]]"
        assert parser.get_files_from_wikilinks(text) == ["a.jpg", "b.png", "a.jpg"]

    def test_strips_whitespace(self, parser):
        assert parser.get_files_from_wikilinks("[[File: spaced name.jpg|thumb]]") == ["spaced name.jpg"]

    @pytest.mark.parametrize(
        "text",
        [
            "[[File:document.pdf]]",  # extension not supported
            "[[Image:a.jpg]]",  # wrong namespace prefix
            "[[file:a.jpg]]",  # prefix is case sensitive
            "[[Some page]]",  # plain link
            "[[Category:Cats]]",  # other namespace
            "no links at all",
            "",
        ],
    )
    def test_ignored_links(self, parser, text):
        assert parser.get_files_from_wikilinks(text) == []

    def test_mixed_valid_and_invalid(self, parser):
        text = "[[File:ok.gif]] [[File:bad.pdf]] [[Image:no.png]] [[File:ok2.jpeg]]"
        assert parser.get_files_from_wikilinks(text) == ["ok.gif", "ok2.jpeg"]


# --------------------------------------------------------------------------
# get_imagestack_titles
# --------------------------------------------------------------------------
IMAGESTACK = "{{Imagestack\n|width=400\n|title=Stack\n|File:a.jpg|0|0\n|File:b.PNG|1|1\n|File:a.jpg|2|2\n}}"


class TestGetImagestackTitles:
    def test_dedup_by_default(self, parser):
        result = parser.get_imagestack_titles(IMAGESTACK)
        assert sorted(result) == ["a.jpg", "b.PNG"]

    def test_keep_duplicates(self, parser):
        result = parser.get_imagestack_titles(IMAGESTACK, filter_duplicates=False)
        assert result == ["a.jpg", "b.PNG", "a.jpg"]

    def test_with_prefix(self, parser):
        result = parser.get_imagestack_titles(IMAGESTACK, with_prefix=True)
        assert sorted(result) == ["File:a.jpg", "File:b.PNG"]

    def test_with_prefix_and_duplicates(self, parser):
        result = parser.get_imagestack_titles(IMAGESTACK, filter_duplicates=False, with_prefix=True)
        assert result == ["File:a.jpg", "File:b.PNG", "File:a.jpg"]

    def test_template_name_is_case_insensitive(self, parser):
        text = "{{imageSTACK\n|File:x.gif|0|0\n}}"
        assert parser.get_imagestack_titles(text) == ["x.gif"]

    @pytest.mark.parametrize("ext", ["jpg", "jpeg", "png", "gif"])
    def test_all_extensions(self, parser, ext):
        text = f"{{{{Imagestack\n|File:img.{ext}|0|0\n}}}}"
        assert parser.get_imagestack_titles(text) == [f"img.{ext}"]

    def test_stops_at_pipe_and_bang(self, parser):
        text = "{{Imagestack|File:p.jpg|0|0|File:q.png!caption}}"
        assert sorted(parser.get_imagestack_titles(text)) == ["p.jpg", "q.png"]

    def test_unsupported_extension_ignored(self, parser):
        text = "{{Imagestack\n|File:doc.pdf|0|0\n|File:ok.png|1|1\n}}"
        assert parser.get_imagestack_titles(text) == ["ok.png"]

    def test_other_templates_ignored(self, parser):
        text = "{{Gallery\n|File:a.jpg\n}}"
        assert parser.get_imagestack_titles(text) == []

    def test_multiple_imagestacks(self, parser):
        text = "{{Imagestack|File:a.jpg|0|0}}\n{{Imagestack|File:b.png|0|0}}"
        assert sorted(parser.get_imagestack_titles(text)) == ["a.jpg", "b.png"]

    def test_no_templates(self, parser):
        assert parser.get_imagestack_titles("plain text") == []

    def test_empty_text(self, parser):
        assert parser.get_imagestack_titles("") == []
        assert parser.get_imagestack_titles("", with_prefix=True) == []


# --------------------------------------------------------------------------
# create_file_text
# --------------------------------------------------------------------------
class TestCreateFileText:
    def test_overall_structure(self, parser, info_template_with_source):
        result = parser.create_file_text(info_template_with_source, NCC_URL)
        lines = result.split("\n")

        assert lines[0] == "== {{int:summary}} =="
        assert "== {{int:license}} ==" in lines
        assert "{{PD-medical}}" in lines
        assert lines[-1] == "[[Category:Files imported from NC Commons]]"
        # the summary section comes before the license section
        assert result.index("{{int:summary}}") < result.index("{{int:license}}")

    def test_appends_link_to_existing_source(self, parser, info_template_with_source):
        result = parser.create_file_text(info_template_with_source, NCC_URL)

        assert "original source" in result
        assert NCC_LINK in result
        # existing source text precedes the new link
        assert result.index("original source") < result.index(NCC_LINK)
        # other arguments are preserved
        assert "|Description = A case" in result
        assert "|Author = Someone" in result

    def test_adds_source_arg_when_missing(self, parser, info_template_without_source):
        result = parser.create_file_text(info_template_without_source, NCC_URL)

        assert "Source" in result
        assert NCC_LINK in result
        assert "|Description = A case" in result

    def test_default_template_when_none_found(self, parser):
        result = parser.create_file_text("just some text without templates", NCC_URL)

        assert "{{Information" in result
        assert "Radiopaedia case ID" in result
        assert NCC_LINK in result
        assert "{{PD-medical}}" in result

    def test_other_template_is_not_treated_as_information(self, parser):
        result = parser.create_file_text("{{Other|a=b}}", NCC_URL)

        assert "{{Other" not in result
        assert "Radiopaedia case ID" in result

    def test_information_name_is_case_insensitive(self, parser):
        wikitext = "{{information\n|Description = lower\n}}"
        result = parser.create_file_text(wikitext, NCC_URL)

        assert "Description = lower" in result
        assert "Radiopaedia case ID" not in result
        assert NCC_LINK in result

    def test_only_first_information_template_is_used(self, parser):
        wikitext = "{{Information\n|Description = first\n}}\n{{Information\n|Description = second\n}}"
        result = parser.create_file_text(wikitext, NCC_URL)

        assert "first" in result
        assert "second" not in result

    def test_cc_license_removed_when_pd_medical_present(self, parser):
        wikitext = "{{Information\n|Description = d\n|Permission = {{CC-BY-NC-SA-3.0}} {{PD-medical}}\n}}"
        result = parser.create_file_text(wikitext, NCC_URL)

        assert "{{CC-BY-NC-SA-3.0}}" not in result
        assert "{{PD-medical}}" in result

    def test_cc_license_kept_without_pd_medical_in_template(self, parser):
        wikitext = "{{Information\n|Description = d\n|Permission = {{CC-BY-NC-SA-3.0}}\n}}"
        result = parser.create_file_text(wikitext, NCC_URL)

        assert "{{CC-BY-NC-SA-3.0}}" in result

    def test_empty_wikitext_uses_default_template(self, parser):
        result = parser.create_file_text("", NCC_URL)

        assert "Radiopaedia case ID" in result
        assert NCC_LINK in result

    def test_no_warning_on_normal_flow(self, parser, info_template_with_source, caplog):
        with caplog.at_level(logging.WARNING):
            parser.create_file_text(info_template_with_source, NCC_URL)

        assert "No information template found" not in caplog.text


# --------------------------------------------------------------------------
# has_information_template
# --------------------------------------------------------------------------
class TestHasInformationTemplate:
    @pytest.mark.parametrize(
        "text",
        [
            "{{Information|a=b}}",
            "{{information|a=b}}",
            "{{INFORMATION\n|a=b\n}}",
            "intro text {{Information}} outro",
        ],
    )
    def test_true(self, parser, text):
        assert parser.has_information_template(text) is True

    @pytest.mark.parametrize(
        "text",
        [
            "",
            "plain text",
            "{{ Information }}",  # whitespace after braces is not matched
            "{{Other|a=b}}",
            "Information without braces",
        ],
    )
    def test_false(self, parser, text):
        assert parser.has_information_template(text) is False
