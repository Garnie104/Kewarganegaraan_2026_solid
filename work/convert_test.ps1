$docPath = "C:\Users\LENOVO\Documents\Kewarganegaraan\work\test_revised.docx"
$pdfPath = "C:\Users\LENOVO\Documents\Kewarganegaraan\work\test_revised.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docPath)
    $pages = $doc.ComputeStatistics(2)
    $doc.SaveAs([ref]$pdfPath, [ref]17)
    $doc.Close($false)
    Write-Output "Word Statistics: Pages = $pages"
} catch {
    Write-Error $_
} finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}

