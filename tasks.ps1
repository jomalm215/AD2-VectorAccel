param(
    [Parameter(Position = 0)]
    [ValidateSet('test-host', 'test-rtl', 'test-usb-public', 'test-usb', 'analyze-usb', 'device-info', 'lint', 'status', 'benchmark')]
    [string]$Task = 'status'
)

$ErrorActionPreference = 'Stop'
$projectRoot = $PSScriptRoot
$previousPythonPath = $env:PYTHONPATH
$env:PYTHONPATH = Join-Path $projectRoot 'host\python'

function Invoke-CheckedPython {
    param([string[]]$PythonArguments)
    & python @PythonArguments
    if ($LASTEXITCODE -ne 0) {
        throw "Python command failed with exit code $LASTEXITCODE"
    }
}

try {
    Push-Location $projectRoot
    switch ($Task) {
        'test-host' {
            Invoke-CheckedPython -PythonArguments @('-m', 'unittest', 'discover', '-s', 'host\python\tests', '-v')
        }
        'test-rtl' {
            Invoke-CheckedPython -PythonArguments @('-m', 'unittest', 'discover', '-s', 'simulation', '-p', 'test_*.py', '-v')
            $iverilog = Get-Command iverilog -ErrorAction SilentlyContinue
            $vvp = Get-Command vvp -ErrorAction SilentlyContinue
            if ($iverilog -and $vvp) {
                New-Item -ItemType Directory -Force -Path build | Out-Null
                & iverilog -g2012 -s tb_dot_product_int8_comb -o build\tb_m1.vvp rtl\dot_product_int8_comb.sv simulation\tb_dot_product_int8_comb.sv
                if ($LASTEXITCODE -ne 0) { throw 'M1 compilation failed' }
                & vvp build\tb_m1.vvp
                if ($LASTEXITCODE -ne 0) { throw 'M1 simulation failed' }
                & iverilog -g2012 -s tb_vectoraccel_m2 -o build\tb_m2.vvp rtl\vectoraccel_m2.sv simulation\tb_vectoraccel_m2.sv
                if ($LASTEXITCODE -ne 0) { throw 'M2 compilation failed' }
                & vvp build\tb_m2.vvp
                if ($LASTEXITCODE -ne 0) { throw 'M2 simulation failed' }
            } else {
                Write-Warning 'LOCAL HDL RERUN SKIPPED: iverilog/vvp are not installed. Retained external M2 HDL evidence is documented separately.'
            }
        }
        'test-usb' {
            Invoke-CheckedPython -PythonArguments @('-m', 'unittest', 'discover', '-s', 'tools\usb\tests', '-p', 'test_*.py', '-v')
        }
        'test-usb-public' {
            Invoke-CheckedPython -PythonArguments @('-m', 'unittest', 'discover', '-s', 'tools\usb\tests_public', '-p', 'test_*.py', '-v')
        }
        'analyze-usb' {
            $captures = @(
                'usb-captures\baseline\01_enumeration_only.pcapng',
                'usb-captures\baseline\02_waveforms_device_open.pcapng',
                'usb-captures\baseline\03_waveforms_device_open_repeat.pcapng',
                'usb-captures\baseline\04_cold_open_A.pcapng',
                'usb-captures\baseline\05_warm_reopen.pcapng',
                'usb-captures\baseline\06_cold_open_B.pcapng'
            )
            Invoke-CheckedPython -PythonArguments (@('tools\usb\capture_summary.py') + $captures + @('--markdown', 'reports\usb\capture_summary.md', '--csv', 'reports\usb\capture_summary.csv'))
            Invoke-CheckedPython -PythonArguments @('tools\usb\compare_captures.py', $captures[1], $captures[2], '--output', 'reports\usb\open_capture_diff.json')
            Invoke-CheckedPython -PythonArguments @('tools\usb\find_candidate_payloads.py', '--baseline', $captures[0], '--open', $captures[1], '--open', $captures[2], '--output-dir', 'reports\usb\candidates')
            Invoke-CheckedPython -PythonArguments @('tools\usb\xilinx_heuristics.py', 'reports\usb\candidates\candidate_001.bin', 'reports\usb\candidates\candidate_001_clock_data.bin', 'reports\usb\candidates\candidate_001_clock_data_bit_reversed.bin', '--output', 'reports\usb\candidates\xilinx_heuristics.json')
            Invoke-CheckedPython -PythonArguments @('tools\usb\phase_analysis.py', $captures[0], '--phase', 'enumeration:5.631988:5.680992', '--output', 'reports\usb\phases01.json')
            Invoke-CheckedPython -PythonArguments @('tools\usb\phase_analysis.py', $captures[1], '--phase', 'capture_start_snapshot:0:0', '--phase', 'open_control:5.615881:5.682475', '--phase', 'pre_initialization_gap:5.682476:6.670719', '--phase', 'device_initialization:6.670720:6.942707', '--phase', 'large_out_candidate:6.942708:7.344329', '--phase', 'post_candidate_queries:7.344330:7.736460', '--phase', 'idle_polling:8.565537:16.539842', '--output', 'reports\usb\phases02.json')
            Invoke-CheckedPython -PythonArguments @('tools\usb\phase_analysis.py', $captures[2], '--phase', 'capture_start_snapshot:0:0', '--phase', 'open_control:5.475867:5.521638', '--phase', 'pre_initialization_gap:5.521639:6.270045', '--phase', 'device_initialization:6.270046:6.445819', '--phase', 'idle_polling:7.389021:14.366414', '--output', 'reports\usb\phases03.json')
            Invoke-CheckedPython -PythonArguments @(
                'tools\usb\cold_warm_cold_analysis.py',
                '--output-json', 'reports\usb\cold_warm_cold_analysis.json',
                '--output-markdown', 'reports\usb\cold_warm_cold_analysis.md',
                '--events-json', 'reports\usb\spartan6_config_events.json',
                '--events-markdown', 'reports\usb\spartan6_config_events.md'
            )
            Invoke-CheckedPython -PythonArguments @(
                'tools\usb\cross_validate_spartan6.py',
                'reports\usb\candidates\candidate_001_clock_data_bit_reversed.bin',
                '--output-markdown', 'reports\usb\parser_cross_validation.md',
                '--output-json', 'reports\usb\parser_cross_validation.json'
            )
            Invoke-CheckedPython -PythonArguments @('tools\usb\analyze_transport_frames.py')
        }
        'device-info' {
            Invoke-CheckedPython -PythonArguments @('-m', 'vectoraccel.cli', 'device-info')
        }
        'lint' {
            Invoke-CheckedPython -PythonArguments @('-m', 'compileall', '-q', 'host\python', 'simulation', 'benchmarks', 'tools\usb')
            $forbidden = Select-String -Path host\python\vectoraccel\*.py -Pattern 'FDwfAnalogOut|FDwfAnalogIO|FDwfDigitalOut|FDwfDigitalIO|FDwfDeviceConfig|FDwfDeviceCalibrate|EEPROM|FT_Prog' -CaseSensitive
            if ($forbidden) {
                $forbidden | Format-Table Path, LineNumber, Line
                throw 'Safety lint found an output, configuration, or calibration API binding'
            }
            $ruff = Get-Command ruff -ErrorAction SilentlyContinue
            if ($ruff) {
                & ruff check host\python simulation benchmarks tools\usb
                if ($LASTEXITCODE -ne 0) { throw 'ruff failed' }
            } else {
                Write-Warning 'ruff not installed; compile and safety lint completed.'
            }
            Write-Output 'Lint: PASS'
        }
        'status' {
            Write-Output "Project root: $projectRoot"
            & python --version
            foreach ($tool in @('iverilog', 'vvp', 'verilator', 'ruff')) {
                $command = Get-Command $tool -ErrorAction SilentlyContinue
                if ($command) { Write-Output "$tool`: $($command.Source)" }
                else { Write-Output "$tool`: NOT FOUND" }
            }
            $tshark = Get-Command tshark -ErrorAction SilentlyContinue
            if (-not $tshark -and (Test-Path -LiteralPath 'C:\Program Files\Wireshark\tshark.exe')) {
                $tshark = Get-Item -LiteralPath 'C:\Program Files\Wireshark\tshark.exe'
            }
            if ($tshark) { Write-Output "tshark: $($tshark.FullName)" }
            else { Write-Output 'tshark: NOT FOUND' }
            if (Test-Path -LiteralPath (Join-Path $projectRoot '.git')) {
                Write-Output 'Project-local Git metadata: present'
            } else {
                Write-Output 'Project-local Git metadata: absent'
            }
            Invoke-CheckedPython -PythonArguments @('-m', 'vectoraccel.cli', 'list')
        }
        'benchmark' {
            Invoke-CheckedPython -PythonArguments @('benchmarks\benchmark_dot_product.py', '--iterations', '100000', '--output', 'reports\cpu_baseline.json')
        }
    }
} finally {
    Pop-Location
    $env:PYTHONPATH = $previousPythonPath
}
