$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

$files = @(
    @{
        Docx = "C:\Users\LENOVO\Documents\Kewarganegaraan\dokumen fix\Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.docx"
        Pdf  = "C:\Users\LENOVO\Documents\Kewarganegaraan\dokumen fix\Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf"
        Name = "Laporan Riset Utama"
    },
    @{
        Docx = "C:\Users\LENOVO\Documents\Kewarganegaraan\dokumen fix\Esai_Media_Massa_Transparansi_Donasi_Ormawa_Kelompok 1.docx"
        Pdf  = "C:\Users\LENOVO\Documents\Kewarganegaraan\dokumen fix\Esai_Media_Massa_Transparansi_Donasi_Ormawa_Kelompok 1.pdf"
        Name = "Esai Media Massa"
    }
)

try {
    foreach ($item in $files) {
        $doc = $word.Documents.Open($item.Docx)
        $pages = $doc.ComputeStatistics(2)
        $doc.SaveAs([ref]$item.Pdf, [ref]17)
        $doc.Close($false)
        Write-Output "$($item.Name): Pages = $pages"
    }
} catch {
    Write-Error $_
} finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}

