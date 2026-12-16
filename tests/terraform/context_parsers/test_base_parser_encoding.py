from checkov.terraform.context_parsers import base_parser
from tests.terraform.context_parsers.mock_context_parser import MockContextParser

TF_TEXT = 'resource "aws_s3_bucket" "b" {\n  tags = { Name = "\u6876 \U0001f680" }\n}\n'


def test_read_file_lines_does_not_use_the_locale_encoding(tmp_path, monkeypatch):
    # On Windows, open() without an encoding uses the ANSI code page (e.g.
    # cp1252 or cp950). Simulate that so the test behaves the same on every OS.
    tf_file = tmp_path / "main.tf"
    tf_file.write_bytes(TF_TEXT.encode("utf-8-sig"))
    real_open = open

    def legacy_open(file, mode="r", *args, **kwargs):
        if "b" not in mode:
            kwargs.setdefault("encoding", "cp950")
        return real_open(file, mode, *args, **kwargs)

    monkeypatch.setattr(base_parser, "open", legacy_open, raising=False)

    parser = MockContextParser()
    parser.tf_file = str(tf_file)

    assert parser._read_file_lines() == list(enumerate(TF_TEXT.splitlines(keepends=True), start=1))
