# WWHI setup for the Surface Pro. Run in PowerShell from this folder:
#   powershell -ExecutionPolicy Bypass -File .\setup_surface.ps1
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path

# 1. Processor: Intel (AMD64) or Snapdragon (ARM64)
$cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1).Name
$arch = $env:PROCESSOR_ARCHITECTURE
Write-Host "CPU: $cpu  |  Architecture: $arch" -ForegroundColor Cyan
$arm = ($arch -eq 'ARM64')

# 2. Apps via winget (you may get a Windows 'allow changes?' prompt for each: click Yes)
$wg = @('--accept-source-agreements','--accept-package-agreements','-e','--silent')
if ($arm) {
  winget install --id BlenderFoundation.Blender --architecture arm64 @wg   # native ARM64 Blender
  winget install --id Python.Python.3.12 --architecture x64 @wg           # x64 Python (emulated): all voice libraries have wheels
} else {
  winget install --id BlenderFoundation.Blender @wg
  winget install --id Python.Python.3.12 @wg
}
winget install --id Gyan.FFmpeg @wg     # x64 build; runs under emulation on ARM
winget install --id Git.Git @wg
$env:Path = [System.Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [System.Environment]::GetEnvironmentVariable('Path','User')

# 3. Python packages + Kokoro voice model
py -3.12 -m pip install --upgrade pip
py -3.12 -m pip install kokoro-onnx soundfile numpy opencv-python pillow faster-whisper
New-Item -ItemType Directory -Force "$here\models", "$here\assets\hdri" | Out-Null
$rel = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0'
foreach ($f in 'kokoro-v1.0.onnx','voices-v1.0.bin') {
  if (-not (Test-Path "$here\models\$f")) { Invoke-WebRequest "$rel/$f" -OutFile "$here\models\$f" }
}
$hdri = "$here\assets\hdri\kloofendal_48d_partly_cloudy_puresky_4k.exr"
if (-not (Test-Path $hdri)) { Invoke-WebRequest 'https://dl.polyhaven.org/file/ph-assets/HDRIs/exr/4k/kloofendal_48d_partly_cloudy_puresky_4k.exr' -OutFile $hdri }

# 4. Output folder
$out = "$env:USERPROFILE\Videos\WWHI\out"; New-Item -ItemType Directory -Force $out | Out-Null
[System.Environment]::SetEnvironmentVariable('WWHI_OUT', $out, 'User'); $env:WWHI_OUT = $out

# 5. Build Max + timed EEVEE test render (full 1080x1920)
$blender = (Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Filter blender.exe | Select-Object -First 1).FullName
Write-Host "Blender: $blender"
& $blender -b -P "$here\pipeline\max_build.py"
& $blender -b -P "$here\videos\06_bolt_vs_cheetah\build.py" -- --bench | Select-String 'BENCH'
