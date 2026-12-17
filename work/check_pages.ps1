$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = Join-Path (Get-Location) "dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx"
$doc = $word.Documents.Open($docPath)
$pages = $doc.ComputeStatistics(2)
$words = $doc.ComputeStatistics(0)
Write-Output "Total Pages: $pages"
Write-Output "Total Words: $words"
$doc.Close($false)
$word.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null

