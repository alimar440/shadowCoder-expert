# Run from PowerShell on a machine with Git and GitHub CLI (gh).
# Publishes only this prepared repository; never stores or prints a GitHub token.
$ErrorActionPreference = 'Stop'
$repositoryName = 'shadowCoder-expert'
Push-Location $PSScriptRoot
try {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'Git is required.' }
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw 'GitHub CLI (gh) is required. Install it, then run gh auth login.' }
    & gh auth status
    if ($LASTEXITCODE -ne 0) { throw 'Run gh auth login, then retry.' }
    $owner = (& gh api user --jq .login).Trim()
    if ($LASTEXITCODE -ne 0 -or $owner -notmatch '^[A-Za-z0-9][A-Za-z0-9-]*$') { throw 'Unable to determine the GitHub account.' }
    if (Test-Path -LiteralPath '.git') {
        throw 'A Git repository already exists here. Inspect its history and remote before publishing manually.'
    }
    & git init --initial-branch main
    if ($LASTEXITCODE -ne 0) { throw 'Git initialization failed.' }
    & git add -- README.md LICENSE .gitignore publish.ps1 skills
    if ($LASTEXITCODE -ne 0) { throw 'Git staging failed.' }
    & git -c user.name='Codingame Expert contributors' -c user.email='contributors@users.noreply.github.com' commit -m 'Publish codingame-expert skill'
    if ($LASTEXITCODE -ne 0) { throw 'Git commit failed.' }
    & gh repo create "$owner/$repositoryName" --public --source . --remote origin --push --description 'Codex skill for hard competitive programming problems, proofs and executable tests'
    if ($LASTEXITCODE -ne 0) { throw 'GitHub publication failed. Local commit retained; inspect the remote before retrying.' }
    Write-Output "https://github.com/$owner/$repositoryName"
    Write-Output "npx skills add $owner/$repositoryName --skill codingame-expert --agent codex -g -y"
} finally { Pop-Location }
