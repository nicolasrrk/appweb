@echo off
cd /d "D:\Nico Ramirez\Ing en sistemas utn\AED\LAB PYTHON"
echo ==========================================
echo  Iniciando EConsumoAR+ en modo desarrollo
echo ==========================================
uvicorn econsumoar.main:app --reload
pause
