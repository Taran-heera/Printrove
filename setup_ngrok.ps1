# Download and setup ngrok
$ngrokUrl = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
$zipPath = "C:\Users\admin\Desktop\ant\ngrok.zip"
$extractPath = "C:\Users\admin\Desktop\ant"

# Download
Write-Host "Downloading ngrok..." -ForegroundColor Green
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$webClient = New-Object System.Net.WebClient
$webClient.DownloadFile($ngrokUrl, $zipPath)
Write-Host "✅ Downloaded" -ForegroundColor Green

# Extract
Write-Host "Extracting..." -ForegroundColor Green
Expand-Archive -Path $zipPath -DestinationPath $extractPath -Force
Write-Host "✅ Extracted" -ForegroundColor Green

# Verify
Write-Host "Testing ngrok..." -ForegroundColor Green
& "$extractPath\ngrok.exe" --version
Write-Host "✅ ngrok ready to use!" -ForegroundColor Green
