$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $inDocx = (Resolve-Path "dokumen fix\Tahap 1_Konsep Konten dan Poin Pesan_Kelompok 1.docx").Path
    $outPdf = [System.IO.Path]::ChangeExtension($inDocx, ".pdf")
    $doc = $word.Documents.Open($inDocx)
    $doc.SaveAs([ref]$outPdf, [ref]17)
    $pages = $doc.ComputeStatistics([Microsoft.Office.Interop.Word.WdStatistic]::wdStatisticPages)
    $doc.Close([ref]$false)
    Write-Output "Tahap 1 PDF: Pages = $pages"
} finally {
    $word.Quit()
}
