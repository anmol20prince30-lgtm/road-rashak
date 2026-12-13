@echo off
setlocal
rem Downloads the optional YOLOv5n vehicle/person detector (about 4 MB).
rem Licence: AGPL-3.0, Copyright Ultralytics - https://github.com/ultralytics/yolov5
set "URL=https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5n.onnx"
set "SHA=04f0e55c26f58d17145b36045780fe1250d5bd2187543e11568e5141d05b3262"
set "TARGET=%~dp0models\traffic.onnx"

echo This downloads YOLOv5n, licensed AGPL-3.0 by Ultralytics.
echo Downloading...
curl.exe -L --fail --silent --show-error -o "%TARGET%.part" "%URL%"
if errorlevel 1 goto failed
certutil -hashfile "%TARGET%.part" SHA256 | findstr /i /x "%SHA%" >nul
if errorlevel 1 goto failed
move /y "%TARGET%.part" "%TARGET%" >nul
echo [OK] Model saved to models\traffic.onnx. Restart Road Rakshak.
exit /b 0

:failed
del "%TARGET%.part" 2>nul
echo [ERROR] Download or checksum verification failed. No model was installed.
exit /b 1
