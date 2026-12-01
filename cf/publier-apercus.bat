@echo off
cd /d "%~dp0.."
echo Publication des apercus camping...
git pull --rebase
git add -A a cf/apercus-camping cf/publier-apercus.bat
git -c user.name=Sitto -c user.email=sitto@example.com commit -m "Liens camping: renvoi vers sitto.pages.dev"
git push
echo.
echo Termine. Cloudflare publie dans quelques minutes.
pause
