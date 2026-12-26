$ErrorActionPreference = "Stop"
if (!(Test-Path "tools/tailwindcss.exe")) { Write-Host "Алдымен .\scripts\install-tailwind.ps1 орындаңыз."; exit 1 }
New-Item -ItemType Directory -Force -Path "static/css" | Out-Null
.\tools\tailwindcss.exe -i .\static\src\input.css -o .\static\css\app.css --minify
