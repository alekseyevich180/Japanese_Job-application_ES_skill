param(
    [Parameter(Mandatory = $true)]
    [string]$InputMarkdown,

    [string]$OutputDocx = "",

    [string]$ReferenceDoc = ""
)

$pandoc = Join-Path $env:LOCALAPPDATA "Pandoc\pandoc.exe"

if (-not (Test-Path $pandoc)) {
    $pandocCommand = Get-Command pandoc.exe -ErrorAction SilentlyContinue
    if ($pandocCommand) {
        $pandoc = $pandocCommand.Source
    }
}

if (-not (Test-Path $pandoc)) {
    throw "Pandoc was not found. Install it or add pandoc.exe to PATH."
}

if (-not (Test-Path $InputMarkdown)) {
    throw "Input Markdown file was not found: $InputMarkdown"
}

if ([string]::IsNullOrWhiteSpace($OutputDocx)) {
    $baseName = [System.IO.Path]::GetFileNameWithoutExtension($InputMarkdown)
    $OutputDocx = Join-Path (Get-Location) "$baseName.docx"
}

$pandocArgs = @($InputMarkdown, "-o", $OutputDocx)

if (-not [string]::IsNullOrWhiteSpace($ReferenceDoc)) {
    if (-not (Test-Path $ReferenceDoc)) {
        throw "Reference Word template was not found: $ReferenceDoc"
    }

    $pandocArgs += @("--reference-doc", $ReferenceDoc)
}

& $pandoc @pandocArgs

if ($LASTEXITCODE -ne 0) {
    throw "Pandoc conversion failed with exit code $LASTEXITCODE."
}

Write-Host "Created: $OutputDocx"
