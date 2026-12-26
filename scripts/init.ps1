<#
.SYNOPSIS
    init.ps1 - Scaffolding y Setup Canonico (Uncle Bob & Clean/FSD Spec) para Windows PowerShell.
    Solo ASCII: Windows PowerShell 5.1 lee mal los archivos UTF-8 sin BOM.
.DESCRIPTION
    Inicializa o actualiza un proyecto descargando la estructura canonica,
    la especificacion tecnica SRS y ejecutando el Guantelete de Restricciones.
.EXAMPLE
    .\scripts\init.ps1 -Type backend -TargetDir mi-backend-app
    .\scripts\init.ps1 -Type frontend -TargetDir . -Upgrade
    .\scripts\init.ps1 -Type backend -TargetDir . -Force
#>
[CmdletBinding()]
param (
    [Parameter(Position = 0, Mandatory = $false)]
    [ValidateSet('backend', 'frontend', 'firmware')]
    [string]$Type,

    [Parameter(Position = 1, Mandatory = $false)]
    [string]$TargetDir = '.',

    [switch]$Upgrade,
    [switch]$Force
)

$Repo = 'datamaq-automation/spec'
# Rama o commit de donde se descarga; el CI usa el commit que prueba
$Ref = if ($env:SPEC_REF) { $env:SPEC_REF } else { 'main' }
$ZipUrl = "https://github.com/$Repo/archive/$Ref.zip"
$RawBaseUrl = "https://raw.githubusercontent.com/$Repo/$Ref"

function Show-Usage {
    Write-Host ''
    Write-Host 'Uso: .\scripts\init.ps1 -Type [backend|frontend|firmware] [-TargetDir DIRECTORIO_DESTINO] [-Upgrade] [-Force]' -ForegroundColor Yellow
    Write-Host ''
    Write-Host 'Modos:'
    Write-Host '  (por defecto) : Inicializacion segura. Se detiene si detecta un proyecto existente.'
    Write-Host '  -Upgrade      : Actualiza unicamente validadores (tests/scripts) y .pre-commit-config.yaml.'
    Write-Host '                  No toca src/, docs/ ni configuraciones personalizadas.'
    Write-Host '  -Force        : Sobreescribe el template completo realizando backup preventivo de docs/.'
    Write-Host ''
    Write-Host 'Ejemplos:'
    Write-Host '  .\scripts\init.ps1 -Type backend -TargetDir mi-backend-app'
    Write-Host '  .\scripts\init.ps1 -Type frontend -TargetDir . -Upgrade'
    Write-Host '  .\scripts\init.ps1 -Type backend -TargetDir . -Force'
    Write-Host ''
}

if (-not $Type) {
    Write-Error 'Debe especificar el parametro -Type como ''backend'', ''frontend'' o ''firmware''.'
    Show-Usage
    exit 1
}

$ErrorActionPreference = 'Stop'  # Una descarga fallida corta la operacion
$env:PYTHONUTF8 = '1'  # Los validadores imprimen emojis

$ResolvedTarget = [System.IO.Path]::GetFullPath($TargetDir)
$ModeDesc = if ($Upgrade) { "Actualizacion (-Upgrade)" } elseif ($Force) { "Sobreescritura forzada (-Force)" } else { "Inicializacion" }

Write-Host '======================================================================' -ForegroundColor Cyan
Write-Host "Operacion: $Type (Modo: $ModeDesc)" -ForegroundColor Cyan
Write-Host "Destino: $ResolvedTarget" -ForegroundColor Cyan
Write-Host '======================================================================' -ForegroundColor Cyan

if (-not (Test-Path -Path $TargetDir)) {
    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
}

$SpecFileName = if ($Type -eq 'backend') { 'srs-spec-backend-fastapi.md' } elseif ($Type -eq 'firmware') { 'srs-spec-firmware-arduino.md' } else { 'srs-spec-frontend-vue-vite.md' }
$DocsDir = Join-Path $TargetDir 'docs'
$SpecPath = Join-Path $DocsDir $SpecFileName

# Deteccion de proyecto preexistente
$SrcDir = Join-Path $TargetDir 'src'
$PackageJson = Join-Path $TargetDir 'package.json'
$RequirementsTxt = Join-Path $TargetDir 'requirements.txt'
$PlatformioIni = Join-Path $TargetDir 'platformio.ini'

$ProjectExists = (Test-Path $SpecPath) -or (Test-Path $SrcDir) -or (Test-Path $PackageJson) -or (Test-Path $RequirementsTxt) -or (Test-Path $PlatformioIni)

if ($ProjectExists -and (-not $Upgrade) -and (-not $Force)) {
    Write-Warning "Se detecto un proyecto preexistente en '$TargetDir'."
    Write-Host 'Para evitar la sobreescritura accidental de tu especificacion personalizada y codigo fuente:' -ForegroundColor Yellow
    Write-Host '  -Upgrade : Actualiza unicamente validadores (tests/scripts) y .pre-commit-config.yaml' -ForegroundColor White
    Write-Host '  -Force   : Sobreescribe el template completo (realiza backup preventivo de docs/)' -ForegroundColor White
    Write-Host ''
    Write-Host 'Ejemplo:' -ForegroundColor Gray
    Write-Host "  .\scripts\init.ps1 -Type $Type -TargetDir $TargetDir -Upgrade" -ForegroundColor Gray
    Write-Host "  .\scripts\init.ps1 -Type $Type -TargetDir $TargetDir -Force" -ForegroundColor Gray
    exit 1
}

if ($Upgrade) {
    Write-Host "Actualizando validadores arquitectonicos, tooling y guia pedagogica ($Type)..." -ForegroundColor Green
    $DocsDir = Join-Path $TargetDir 'docs'
    if (-not (Test-Path $DocsDir)) { New-Item -ItemType Directory -Path $DocsDir -Force | Out-Null }
    Invoke-WebRequest -Uri "$RawBaseUrl/docs/guia-andamiaje-proyectos.md" -OutFile (Join-Path $DocsDir 'guia-andamiaje-proyectos.md') -UseBasicParsing
    if ($Type -eq 'backend') {
        $TestsDir = Join-Path $TargetDir 'tests'
        if (-not (Test-Path $TestsDir)) { New-Item -ItemType Directory -Path $TestsDir -Force | Out-Null }
        Invoke-WebRequest -Uri "$RawBaseUrl/backend/template/tests/test_architecture.py" -OutFile (Join-Path $TestsDir 'test_architecture.py') -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/backend/template/tests/test_god_components.py" -OutFile (Join-Path $TestsDir 'test_god_components.py') -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/backend/template/tests/test_clean_design.py" -OutFile (Join-Path $TestsDir 'test_clean_design.py') -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/backend/template/.pre-commit-config.yaml" -OutFile (Join-Path $TargetDir '.pre-commit-config.yaml') -UseBasicParsing
    } elseif ($Type -eq 'firmware') {
        $ScriptsDir = Join-Path $TargetDir 'scripts'
        New-Item -ItemType Directory -Path (Join-Path $ScriptsDir 'tests') -Force | Out-Null
        foreach ($Validador in 'cpp_lexico', 'test_architecture', 'test_god_components', 'test_clean_design', 'tests/test_reglas') {
            Invoke-WebRequest -Uri "$RawBaseUrl/firmware/template/scripts/$Validador.py" -OutFile (Join-Path $ScriptsDir "$Validador.py") -UseBasicParsing
        }
        Invoke-WebRequest -Uri "$RawBaseUrl/firmware/template/.pre-commit-config.yaml" -OutFile (Join-Path $TargetDir '.pre-commit-config.yaml') -UseBasicParsing
    } else {
        $ScriptsDir = Join-Path $TargetDir 'scripts'
        if (-not (Test-Path $ScriptsDir)) { New-Item -ItemType Directory -Path $ScriptsDir -Force | Out-Null }
        Invoke-WebRequest -Uri "$RawBaseUrl/frontend/template/scripts/test_architecture.mjs" -OutFile (Join-Path $ScriptsDir 'test_architecture.mjs') -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/frontend/template/scripts/test_god_components.mjs" -OutFile (Join-Path $ScriptsDir 'test_god_components.mjs') -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/frontend/template/scripts/test_clean_design.mjs" -OutFile (Join-Path $ScriptsDir 'test_clean_design.mjs') -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/frontend/template/.pre-commit-config.yaml" -OutFile (Join-Path $TargetDir '.pre-commit-config.yaml') -UseBasicParsing
    }
} else {
    if ($Force -and (Test-Path $SpecPath)) {
        $Timestamp = (Get-Date).ToString("yyyyMMddHHmmss")
        $BackupSpec = "$SpecPath.backup.$Timestamp"
        Write-Host "Realizando backup preventivo de la especificacion en: $BackupSpec" -ForegroundColor Yellow
        Copy-Item -Path $SpecPath -Destination $BackupSpec -Force
    }

    $Guid = [System.Guid]::NewGuid().ToString()
    $TempZip = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "spec-$Guid.zip")
    $TempExtract = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "spec-$Guid")

    try {
        # 1. Descargar y descomprimir zip de GitHub
        Write-Host "1/3 Descargando scaffolding del template ($Type)..." -ForegroundColor Green
        Invoke-WebRequest -Uri $ZipUrl -OutFile $TempZip -UseBasicParsing
        Expand-Archive -Path $TempZip -DestinationPath $TempExtract -Force

        $SourceTemplateDir = Join-Path $TempExtract "spec-$Ref\$Type\template"
        if (Test-Path $SourceTemplateDir) {
            Copy-Item -Path "$SourceTemplateDir\*" -Destination $TargetDir -Recurse -Force
            Get-ChildItem -Path $SourceTemplateDir -Force | Where-Object { $_.Name.StartsWith('.') } | ForEach-Object {
                Copy-Item -Path $_.FullName -Destination $TargetDir -Force -Recurse
            }
        } else {
            Write-Error "No se encontro el directorio de plantilla en el archivo descargado: $SourceTemplateDir"
            exit 1
        }

        # 2. Descargar la especificacion tecnica SRS y guia pedagogica a docs/
        Write-Host '2/3 Descargando especificacion SRS y guia pedagogica a docs/...' -ForegroundColor Green
        if (-not (Test-Path $DocsDir)) {
            New-Item -ItemType Directory -Path $DocsDir -Force | Out-Null
        }

        if ($Type -eq 'backend') {
            $SrsUrl = "$RawBaseUrl/backend/srs-spec-backend-fastapi.md"
        } elseif ($Type -eq 'firmware') {
            $SrsUrl = "$RawBaseUrl/firmware/srs-spec-firmware-arduino.md"
        } else {
            $SrsUrl = "$RawBaseUrl/frontend/srs-spec-frontend-vue-vite.md"
        }
        Invoke-WebRequest -Uri $SrsUrl -OutFile $SpecPath -UseBasicParsing
        Invoke-WebRequest -Uri "$RawBaseUrl/docs/guia-andamiaje-proyectos.md" -OutFile (Join-Path $DocsDir 'guia-andamiaje-proyectos.md') -UseBasicParsing
    } finally {
        if (Test-Path $TempZip) { Remove-Item -Path $TempZip -Force -ErrorAction SilentlyContinue }
        if (Test-Path $TempExtract) { Remove-Item -Path $TempExtract -Recurse -Force -ErrorAction SilentlyContinue }
    }
}

# 3. Validar de inmediato el Guantelete de Restricciones
Write-Host 'Ejecutando Guantelete de Restricciones sobre el proyecto...' -ForegroundColor Green
Push-Location $TargetDir
try {
    if ($Type -eq 'backend' -or $Type -eq 'firmware') {
        $ValidatorsDir = if ($Type -eq 'firmware') { 'scripts' } else { 'tests' }
        if (Get-Command python -ErrorAction SilentlyContinue) {
            python "$ValidatorsDir/test_architecture.py"
            python "$ValidatorsDir/test_god_components.py"
            python "$ValidatorsDir/test_clean_design.py"
        } elseif (Get-Command py -ErrorAction SilentlyContinue) {
            py "$ValidatorsDir/test_architecture.py"
            py "$ValidatorsDir/test_god_components.py"
            py "$ValidatorsDir/test_clean_design.py"
        } else {
            Write-Warning 'Python no esta en el PATH para validar localmente en este momento.'
        }
    } else {
        if (Get-Command node -ErrorAction SilentlyContinue) {
            node scripts/test_architecture.mjs
            node scripts/test_god_components.mjs
            node scripts/test_clean_design.mjs
        } else {
            Write-Warning 'Node.js no esta en el PATH para validar localmente en este momento.'
        }
    }
} finally {
    Pop-Location
}

Write-Host ''
Write-Host '======================================================================' -ForegroundColor Cyan
if ($Upgrade) {
    Write-Host "Validadores y tooling de $Type actualizados con exito en $TargetDir!" -ForegroundColor Cyan
} else {
    Write-Host "Proyecto $Type inicializado con exito en $TargetDir!" -ForegroundColor Cyan
}
Write-Host '======================================================================' -ForegroundColor Cyan
if ($Type -eq 'backend') {
    Write-Host 'Proximos pasos:'
    Write-Host "  1. cd $TargetDir"
    Write-Host '  2. Copy-Item .env.example .env (si es un proyecto nuevo)'
    Write-Host '  3. pytest tests/test_architecture.py -v'
} elseif ($Type -eq 'firmware') {
    Write-Host 'Proximos pasos:'
    Write-Host "  1. cd $TargetDir"
    Write-Host '  2. pio test -e native  # Pruebas en la PC, sin placa (requiere PlatformIO y g++)'
    Write-Host '  3. pio run             # Compila para la placa'
} else {
    Write-Host 'Proximos pasos:'
    Write-Host "  1. cd $TargetDir"
    Write-Host '  2. Copy-Item .env.example .env.local (si es un proyecto nuevo)'
    Write-Host '  3. npm install'
    Write-Host '  4. npm run test:all'
}
Write-Host '======================================================================' -ForegroundColor Cyan
