$docPath = 'c:\Users\LENOVO\Documents\Kewarganegaraan\dokumen blum fix\Artikel_Riset_PKn_Transparansi_Donasi_Astacala_Civic_Integrity.docx'
$pdfPath = 'c:\Users\LENOVO\Documents\Kewarganegaraan\dokumen blum fix\Artikel_Riset_PKn_Transparansi_Donasi_Astacala_Civic_Integrity.pdf'

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docPath)
    $pages = $doc.ComputeStatistics(2) # 2 = wdStatisticPages
    $words = $doc.ComputeStatistics(0) # 0 = wdStatisticWords
    Write-Host "Word COM Pages: $pages"
    Write-Host "Word COM Words: $words"
    $doc.ExportAsFixedFormat($pdfPath, 17) # 17 = wdExportFormatPDF
    $doc.Close($false)
    Write-Host "PDF successfully created: $pdfPath"
} finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
}

