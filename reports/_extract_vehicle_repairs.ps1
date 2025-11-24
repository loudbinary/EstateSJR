$csv = Import-Csv 'C:\Users\charl\AI\EstateLawyer\SJR\data\Timothy West Estate Accounting - AllTransactionsFixedUp.csv'
$matches = $csv | Where-Object { ($_.description -match 'Hometown Transmission|Ray Skillman') -or ($_.payee -match 'Hometown Transmission|Ray Skillman') } | Where-Object { [double]($_.withdrawal -replace ',','') -gt 0 }

Write-Host 'PERSONAL VEHICLE REPAIR PAYMENTS:'
$matches | Select-Object date,check_number,payee,description,withdrawal | Format-Table -AutoSize

Write-Host ''
Write-Host 'GROUPED TOTALS:'
$matches | Group-Object payee | ForEach-Object {
  $sum = ($_.Group | ForEach-Object { [double]($_.withdrawal -replace ',','') }) | Measure-Object -Sum
  Write-Host ("$($_.Name) Count=$($_.Count) Total=$" + ('{0:F2}' -f $sum.Sum))
}
$overall = ($matches | ForEach-Object { [double]($_.withdrawal -replace ',','') }) | Measure-Object -Sum
Write-Host ("OVERALL TOTAL=$" + ('{0:F2}' -f $overall.Sum))
