$ErrorActionPreference = "Stop"
$version = "v4.1.11"
$asset = "tailwindcss-windows-x64.exe"
$url = "https://github.com/tailwindlabs/tailwindcss/releases/download/$version/$asset"
New-Item -ItemType Directory -Force -Path "tools" | Out-Null
Write-Host "Tailwind CSS standalone CLI жүктелуде..."
Invoke-WebRequest -Uri $url -OutFile "tools/tailwindcss.exe"
Write-Host "Дайын. Енді .\scripts\watch-tailwind.ps1 командасын орындаңыз."
