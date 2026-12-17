$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $inDocx = (Resolve-Path "dokumen fix\Bukti_Publikasi_Proyek_Riset_Kelompok 1.docx").Path
    $outPdf = [System.IO.Path]::ChangeExtension($inDocx, ".pdf")
    $doc = $word.Documents.Open($inDocx)
    $doc.SaveAs([ref]$outPdf, [ref]17) # wdFormatPDF = 17
    $pages = $doc.ComputeStatistics([Microsoft.Office.Interop.Word.WdStatistic]::wdStatisticPages)
    $doc.Close([ref]$false)
    Write-Output "Bukti Publikasi: Pages = $pages"
} finally {
    $word.Quit()
}

