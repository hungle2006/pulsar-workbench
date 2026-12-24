# Downloads a version-pinned official installer. Never executes it.
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)]
    [ValidatePattern('^[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9]+(?:[.-][a-zA-Z0-9]+)*)?$')]
    [string]$Version,
    [Parameter(Mandatory=$true)]
    [ValidatePattern('^[a-fA-F0-9]{64}$')]
    [string]$Sha256
)
$ErrorActionPreference = 'Stop'
$filename = "PulsarWorkbenchSetup-$Version.exe"
$url = "https://github.com/hungle2006/pulsar-workbench/releases/download/v$Version/$filename"
$destination = Join-Path (Get-Location).Path $filename
if (Test-Path -LiteralPath $destination) { throw 'Destination already exists. Refusing to overwrite.' }
$stage = Join-Path (Get-Location).Path ("." + [guid]::NewGuid().ToString('N') + ".download")
try {
    Invoke-WebRequest -Uri $url -OutFile $stage -UseBasicParsing -MaximumRedirection 5
    $actual = (Get-FileHash -LiteralPath $stage -Algorithm SHA256).Hash
    if ($actual -ne $Sha256) { throw 'SHA-256 mismatch. The installer will not be released.' }
    [System.IO.File]::Move($stage, $destination)
    Write-Output "Verified installer downloaded to: $destination"
    Write-Output 'Review Windows publisher information before manually opening the file. Nothing has been executed.'
} finally {
    if (Test-Path -LiteralPath $stage) { Remove-Item -LiteralPath $stage -Force }
}
