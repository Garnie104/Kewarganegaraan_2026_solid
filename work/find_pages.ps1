$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docs = @(
    "dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx",
    "dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx"
)
foreach ($d in $docs) {
    $docPath = Join-Path (Get-Location) $d
    $doc = $word.Documents.Open($docPath)
    Write-Output "=== $d ==="
    for ($i=1; $i -le $doc.Paragraphs.Count; $i++) {
        $p = $doc.Paragraphs.Item($i)
        $page = $p.Range.Information(3)
        $txt = $p.Range.Text.Trim()
        if ($txt.Length -gt 0) {
            if ($txt.Length -gt 45) { $txt = $txt.Substring(0, 45) + "..." }
            Write-Output "Page $page : $txt"
        }
    }
    $doc.Close($false)
}
$word.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
