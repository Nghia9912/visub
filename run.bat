@echo off
echo Dang khoi dong ViSub AI...
:: Kich hoat moi truong ao
call .\venv\Scripts\Activate.bat

:: Mo trinh duyet truc tiep den giao dien Web
start http://127.0.0.1:8000/web/index.html

:: Chay may chu
echo Dang chay Server. Neu trinh duyet chua kip hien thi, ban hay nhan F5 nhe!
uvicorn app.main:app --reload

pause
