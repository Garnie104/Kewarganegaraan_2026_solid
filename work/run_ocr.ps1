Add-Type -AssemblyName System.Drawing
[Windows.Globalization.Language, Windows.Foundation.UniversalApiContract, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation.UniversalApiContract, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Foundation.UniversalApiContract, ContentType = WindowsRuntime] | Out-Null

function Run-Ocr($path) {
    $fullPath = (Resolve-Path $path).Path
    $file = [Windows.Storage.StorageFile]::GetFileFromPathAsync($fullPath).GetAwaiter().GetResult()
    $stream = $file.OpenAsync([Windows.Storage.FileAccessMode]::Read).GetAwaiter().GetResult()
    $decoder = [Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream).GetAwaiter().GetResult()
    $bitmap = $decoder.GetSoftwareBitmapAsync().GetAwaiter().GetResult()
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
    $ocrResult = $engine.RecognizeAsync($bitmap).GetAwaiter().GetResult()
    return $ocrResult.Text
}

try {
    $res1 = Run-Ocr "contoh publikasi\Screenshot 2026-11-04 201532.png"
    Write-Host "=== OCR Screenshot 2026-11-04 201532.png ==="
    Write-Host $res1
} catch {
    Write-Host "Error res1: $_"
}

try {
    $res2 = Run-Ocr "work\extracted_0_0.png"
    Write-Host "=== OCR extracted_0_0.png ==="
    Write-Host $res2
} catch {
    Write-Host "Error res2: $_"
}

