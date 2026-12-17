param(
    [Parameter(Mandatory = $true)][string]$Source,
    [ValidateRange(1, 100000)][int]$FirstPage = 1,
    [ValidateRange(1, 100000)][int]$LastPage = 1,
    [ValidateRange(72, 600)][int]$Dpi = 150,
    [switch]$NoPreview
)

$ErrorActionPreference = 'Stop'
if ($LastPage -lt $FirstPage) { throw 'LastPage must be at least FirstPage.' }
$sourceFile = Get-Item -LiteralPath $Source
if ($sourceFile.PSIsContainer -or $sourceFile.Extension -ne '.tex') {
    throw 'Source must be an existing .tex file.'
}

$savedPath = $env:PATH
try {
    if (-not (Get-Command latexmk -ErrorAction SilentlyContinue)) {
        $localTexBin = 'D:/texlive/2026/bin/windows'
        if (-not (Test-Path -LiteralPath "$localTexBin/latexmk.exe")) {
            throw 'latexmk is unavailable. Install TeX Live and restart the app.'
        }
        $env:PATH = "$localTexBin;$env:PATH"
    }
    $latexmk = (Get-Command latexmk -ErrorAction Stop).Source
    Push-Location -LiteralPath $sourceFile.DirectoryName
    try {
        & $latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 -outdir=build $sourceFile.Name
        if ($LASTEXITCODE -ne 0) { throw 'LaTeX compilation failed; see build/*.log.' }
        $pdf = Join-Path $sourceFile.DirectoryName ('build/' + $sourceFile.BaseName + '.pdf')
        if (-not (Test-Path -LiteralPath $pdf)) { throw 'The expected PDF was not generated.' }
        Write-Output "PDF: $pdf"
        if (-not $NoPreview) {
            $renderer = (Get-Command pdftoppm -ErrorAction Stop).Source
            $prefix = Join-Path $sourceFile.DirectoryName 'build/page'
            & $renderer -png -r $Dpi -f $FirstPage -l $LastPage $pdf $prefix
            if ($LASTEXITCODE -ne 0) { throw 'PDF page rendering failed.' }
            Write-Output "Page images: $prefix-*.png"
        }
    } finally {
        Pop-Location
    }
} finally {
    $env:PATH = $savedPath
}
