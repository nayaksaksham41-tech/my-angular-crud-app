@echo off
REM CRUD App - GitHub Push Setup Script
REM This script automates git initialization and GitHub setup

echo.
echo ============================================
echo   CRUD App - GitHub Push Setup
echo ============================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH
    echo Please download and install Git from: https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

echo ✓ Git is installed
echo.

REM Configure Git
echo Configuring Git user...
git config --global user.name "Saksham Nayak"
git config --global user.email "nayaksaksharm41@gmail.com"
echo ✓ Git configured
echo.

REM Initialize repository
echo Initializing Git repository...
git init
echo ✓ Repository initialized
echo.

REM Add files
echo Adding files to staging area...
git add .
echo ✓ Files added
echo.

REM Commit
echo Creating initial commit...
git commit -m "Initial commit: Full-stack CRUD app with Angular and Flask"
echo ✓ Initial commit created
echo.

REM Display status
echo Current Git status:
echo.
git status
echo.

REM Instructions
echo ============================================
echo   Next Steps:
echo ============================================
echo.
echo 1. Go to: https://github.com/new
echo 2. Create a new repository named: my-angular-crud-app
echo 3. Copy these commands and run them:
echo.
echo    git branch -M main
echo    git remote add origin https://github.com/nayaksaksharm41-tech/my-angular-crud-app.git
echo    git push -u origin main
echo.
echo 4. When prompted, authenticate using:
echo    - Personal Access Token, or
echo    - GitHub CLI (gh auth login), or
echo    - SSH Key
echo.
echo ============================================
echo.
pause
