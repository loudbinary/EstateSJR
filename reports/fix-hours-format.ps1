# Script to convert "X hours" notation to "Time: Y hours / Amount: $X" format
# Formula: X ÷ 60 = Y hours (since values represent dollars at $60/hour rate)

$filePath = "ADMINISTRATIVE-WORK-LOG.md"
$content = Get-Content $filePath -Raw

# Pattern 1: (X hours, $Y mileage) -> (Time: X/60 hours / Amount: $X, Mileage: $Y)
$content = $content -replace '\((\d+) hours, \$([0-9.]+) mileage\)', {
    $dollars = [int]$matches[1]
    $mileage = $matches[2]
    $hours = $dollars / 60.0
    "(Time: $hours hours / Amount: `$$dollars, Mileage: `$$mileage)"
}

# Pattern 2: (X hours) -> (Time: X/60 hours / Amount: $X)
$content = $content -replace '\((\d+) hours\)', {
    $dollars = [int]$matches[1]
    $hours = $dollars / 60.0
    "(Time: $hours hours / Amount: `$$dollars)"
}

$content | Set-Content $filePath -NoNewline

Write-Host "Conversion complete!"
