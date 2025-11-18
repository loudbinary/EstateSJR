# Proper script to convert hours notation
$filePath = "ADMINISTRATIVE-WORK-LOG.md"
$lines = Get-Content $filePath

$newLines = foreach ($line in $lines) {
    # Process each line individually
    if ($line -match '^\s*-\s+\*\*\d{4}-\d{2}-\d{2}\*\*') {
        # This is an entry line
        # Pattern 1: (X hours, $Y mileage)
        if ($line -match '\((\d+) hours, \$([0-9.]+) mileage\)') {
            $dollars = [int]$matches[1]
            $mileage = $matches[2]
            $hours = $dollars / 60.0
            $newFormat = "(Time: $hours hours / Amount: `$$dollars, Mileage: `$$mileage)"
            $line = $line -replace '\(\d+ hours, \$[0-9.]+ mileage\)', $newFormat
        }
        # Pattern 2: (X hours)
        elseif ($line -match '\((\d+) hours\)') {
            $dollars = [int]$matches[1]
            $hours = $dollars / 60.0
            $newFormat = "(Time: $hours hours / Amount: `$$dollars)"
            $line = $line -replace '\(\d+ hours\)', $newFormat
        }
    }
    $line
}

$newLines | Set-Content $filePath
Write-Host "Conversion complete!"
