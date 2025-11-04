# Quick API Key Setup Script
# Run this to easily configure your API keys

Write-Host @"

╔════════════════════════════════════════════════════════╗
║           API KEY CONFIGURATION WIZARD                ║
╚════════════════════════════════════════════════════════╝

This script will help you configure API keys for:
  • Google Gemini (FREE tier available)
  • OpenAI GPT (Paid)
  • Anthropic Claude (Paid)

"@ -ForegroundColor Cyan

Write-Host "Do you have an API key to configure? (y/n): " -ForegroundColor Yellow -NoNewline
$hasKey = Read-Host

if ($hasKey -eq 'y' -or $hasKey -eq 'Y') {
    Write-Host "`nWhich provider?" -ForegroundColor Cyan
    Write-Host "1. Gemini (FREE)" -ForegroundColor Green
    Write-Host "2. OpenAI (Paid)" -ForegroundColor Yellow
    Write-Host "3. Anthropic Claude (Paid)" -ForegroundColor Yellow
    Write-Host "Choice (1/2/3): " -ForegroundColor White -NoNewline
    $provider = Read-Host
    
    $providerName = switch ($provider) {
        "1" { "gemini" }
        "2" { "openai" }
        "3" { "anthropic" }
        default { "gemini" }
    }
    
    Write-Host "`nEnter your $providerName API key: " -ForegroundColor Yellow -NoNewline
    $apiKey = Read-Host
    
    # Create data directory if doesn't exist
    $dataDir = "data"
    if (-not (Test-Path $dataDir)) {
        New-Item -ItemType Directory -Path $dataDir | Out-Null
    }
    
    # Load existing keys or create new
    $keysFile = "data/api_keys.json"
    if (Test-Path $keysFile) {
        $keys = Get-Content $keysFile | ConvertFrom-Json -AsHashtable
    } else {
        $keys = @{}
    }
    
    # Add new key
    $keys[$providerName] = $apiKey
    
    # Save to file
    $keys | ConvertTo-Json | Set-Content $keysFile
    
    Write-Host "`n✓ API key saved successfully!" -ForegroundColor Green
    Write-Host "✓ File: $keysFile" -ForegroundColor Green
    Write-Host "`nNext steps:" -ForegroundColor Cyan
    Write-Host "  1. Restart the backend server (close and reopen the backend PowerShell window)" -ForegroundColor White
    Write-Host "  2. Or just go to http://localhost:3000" -ForegroundColor White
    Write-Host "  3. Go to Query tab" -ForegroundColor White
    Write-Host "  4. Select '$providerName' model" -ForegroundColor White
    Write-Host "  5. Try your query!`n" -ForegroundColor White
    
} else {
    Write-Host "`nNo problem! Here's how to get a FREE API key:" -ForegroundColor Yellow
    Write-Host "`nGOOGLE GEMINI (Recommended - FREE):" -ForegroundColor Green
    Write-Host "  1. Open: https://makersuite.google.com/app/apikey" -ForegroundColor Cyan
    Write-Host "  2. Sign in with Google account" -ForegroundColor White
    Write-Host "  3. Click 'Create API Key'" -ForegroundColor White
    Write-Host "  4. Copy the key (starts with 'AIza')" -ForegroundColor White
    Write-Host "  5. Run this script again and paste it`n" -ForegroundColor White
    Write-Host "Or configure via web interface:" -ForegroundColor Yellow
    Write-Host "  • Go to: http://localhost:3000/settings" -ForegroundColor Cyan
    Write-Host "  • Find 'API Configuration'" -ForegroundColor White
    Write-Host "  • Paste your key and click Save`n" -ForegroundColor White
}

Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
