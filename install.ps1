$ErrorActionPreference = "Stop"

$src = Split-Path -Parent $MyInvocation.MyCommand.Path
$target = Join-Path $env:USERPROFILE ".config\opencode"

if (Test-Path -LiteralPath $target) {
    $bak = "${target}.bak-" + (Get-Date -Format "yyyyMMdd-HHmmss")
    Copy-Item -LiteralPath $target -Destination $bak -Recurse -Force
    Write-Host "Backed up existing config to: $bak"
}

New-Item -ItemType Directory -Path $target -Force | Out-Null

# Skip repo metadata: .git would copy the whole history, docs is release evidence only
$exclude = @('.git', '.gitignore', '.gitattributes', 'docs')
Get-ChildItem -LiteralPath $src -Force |
    Where-Object { $exclude -notcontains $_.Name } |
    ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse -Force
    }

Write-Host "Installed to: $target"
Write-Host "Restart opencode, open a new session, switch to the loader agent, then try: 01: hello"
