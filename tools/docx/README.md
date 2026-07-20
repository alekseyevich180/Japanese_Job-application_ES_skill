# DOCX tools

Document-conversion utilities used by this repository.

## Files

- `build_furigana_docx.py`: converts simple UTF-8 Markdown into a Word document and adds Japanese furigana.
- `convert_markdown_to_docx.ps1`: converts Markdown to Word through Pandoc, with optional Word reference-template support.
- `requirements.txt`: direct Python dependencies for the furigana builder.
- `vendor/`: locally vendored third-party Python packages. This directory is generated dependency code, not project scripts; do not edit its contents manually.

## Usage

Create a DOCX file with Japanese furigana:

```powershell
python .\tools\docx\build_furigana_docx.py .\input.md --out .\output.docx --title "面接稿（ルビ付き）"
```

Convert Markdown with Pandoc:

```powershell
.\tools\docx\convert_markdown_to_docx.ps1 -InputMarkdown .\input.md -OutputDocx .\output.docx
```

The checked-in `vendor/` binaries target 64-bit Windows and Python 3.11. The Python tool uses that directory when it is present. For another Python version or platform, rebuild it with that interpreter by removing its generated contents and installing the pinned direct dependencies into it:

```powershell
python -m pip install --target .\tools\docx\vendor -r .\tools\docx\requirements.txt
```
