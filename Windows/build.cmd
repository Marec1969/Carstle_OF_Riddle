@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul || exit /b 1
python verify.py --sync || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 /LD /MT /FIquest_build.h game.cpp /Fe:questpreview.dll || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 route_test.cpp && route_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 inventory_test.cpp && inventory_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 glass_test.cpp && glass_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 orchard_test.cpp && orchard_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 checkpoint_test.cpp && checkpoint_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 patrol_test.cpp && patrol_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 dive_test.cpp && dive_test.exe || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 feast_test.cpp && feast_test.exe || exit /b 1
python winden_test.py || exit /b 1
cl /nologo /std:c++17 /EHsc /O2 raumklang_test.cpp && raumklang_test.exe || exit /b 1
