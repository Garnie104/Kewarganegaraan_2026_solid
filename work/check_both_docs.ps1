$files = @(
    "dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx",
    "dokumen blum fix\Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx",
    "dokumen blum fix\Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx"
)

$word = New-Object -ComObject Word.Application
$word.Visible = $false

try {
    foreach ($f in $files) {
        $p = Resolve-Path $f
        $doc = $word.Documents.Open($p.Path)
        $pages = $doc.ComputeStatistics(2)
        $words = $doc.ComputeStatistics(0)
        Write-Host "File: $f"
        Write-Host "Total Pages: $pages"
        Write-Host "Total Words: $words"
        Write-Host "--------------------------------------"
        $doc.Close($false)
    }
} finally {
    $word.Quit()
}
