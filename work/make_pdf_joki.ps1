$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\LENOVO\Documents\Kewarganegaraan\dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx"
$pdfPath = "C:\Users\LENOVO\Documents\Kewarganegaraan\dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.pdf"
$doc = $word.Documents.Open($docPath)
$doc.ExportAsFixedFormat($pdfPath, 17)
$doc.Close($false)
$word.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
Write-Output "Joki PDF updated successfully"

