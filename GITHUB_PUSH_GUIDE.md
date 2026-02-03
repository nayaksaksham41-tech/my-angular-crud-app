# GitHub Push Guide

## Step 1: Download and Install Git

**Option A: Direct Download (Recommended)**
1. Visit: https://git-scm.com/download/win
2. Download the latest Windows installer (64-bit)
3. Run the installer
4. Select default options and complete installation
5. Restart your computer or terminal

**Option B: Windows Package Manager (winget)**
```powershell
winget install Git.Git
```

**Option C: Windows Store**
- Search for "Git" in Microsoft Store
- Click Install

---

## Step 2: Verify Git Installation

Open PowerShell and run:
```powershell
git --version
```

You should see: `git version 2.x.x.windows.x`

---

## Step 3: Configure Git User

```powershell
git config --global user.name "Saksham Nayak"
git config --global user.email "nayaksaksharm41@gmail.com"
```

Verify configuration:
```powershell
git config --global --list
```

---

## Step 4: Initialize Git Repository Locally

```powershell
cd "c:\Users\Saksham\my-angular-ui"
git init
```

---

## Step 5: Add Files to Git

```powershell
git add .
```

View what will be committed:
```powershell
git status
```

---

## Step 6: Create Initial Commit

```powershell
git commit -m "Initial commit: Full-stack CRUD app with Angular and Flask"
```

---

## Step 7: Create New Repository on GitHub

1. Log in to GitHub: https://github.com/login
2. Click **+** (top right) → **New repository**
3. Fill in details:
   - **Repository name**: `my-angular-crud-app`
   - **Description**: `Full-stack CRUD application with Angular frontend and Python Flask backend with SQLite database`
   - **Visibility**: Public (or Private)
   - **Add README**: NO (we have one)
   - **Add .gitignore**: NO (we have one)
4. Click **Create repository**

---

## Step 8: Add Remote and Push

After creating the repo, GitHub shows these commands. Copy and run them:

```powershell
cd "c:\Users\Saksham\my-angular-ui"
git branch -M main
git remote add origin https://github.com/nayaksaksharm41-tech/my-angular-crud-app.git
git push -u origin main
```

**Note**: Replace `nayaksaksharm41-tech` with your actual GitHub username if different.

---

## Step 9: Authenticate with GitHub

When you run `git push`, you'll be asked to authenticate. Choose one:

### Option A: Personal Access Token (Token Authentication)
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Click "Generate new token"
3. Set expiration to 90 days
4. Check `repo` scope
5. Generate and copy the token
6. Paste it when prompted for password

### Option B: GitHub CLI (Easier)
```powershell
# Install GitHub CLI
winget install GitHub.cli

# Authenticate
gh auth login

# Follow the prompts
# Choose HTTPS
# Authorize via browser
```

Then push again:
```powershell
git push -u origin main
```

### Option C: SSH Key (Most Secure)
1. Generate SSH key:
```powershell
ssh-keygen -t ed25519 -C "nayaksaksharm41@gmail.com"
```
2. Press Enter for all prompts
3. Add to SSH agent:
```powershell
ssh-add $env:USERPROFILE\.ssh\id_ed25519
```
4. View public key:
```powershell
Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub
```
5. Go to GitHub → Settings → SSH keys → New SSH key
6. Paste the public key and save
7. Use SSH remote:
```powershell
git remote remove origin
git remote add origin git@github.com:nayaksaksharm41-tech/my-angular-crud-app.git
git push -u origin main
```

---

## Step 10: Verify Push

Check your GitHub repository:
- Go to: https://github.com/nayaksaksharm41-tech/my-angular-crud-app
- Verify all files are there
- Check commits tab

---

## Future Commits

After initial setup, to push changes:

```powershell
# Make changes to files...

# Stage changes
git add .

# Commit
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## Common Commands

| Command | Purpose |
|---------|---------|
| `git status` | See modified files |
| `git log` | View commit history |
| `git pull` | Get latest from GitHub |
| `git clone <url>` | Clone repository |
| `git branch` | List branches |
| `git checkout -b <name>` | Create new branch |

---

## Troubleshooting

### Error: "fatal: not a git repository"
```powershell
# Initialize git in the correct directory
cd "c:\Users\Saksham\my-angular-ui"
git init
```

### Error: "Permission denied" or "Access denied"
- Make sure you've authenticated
- Check your Personal Access Token or SSH key
- Verify username is correct

### Error: "Repo already exists on GitHub"
- Don't create the repo in GitHub first
- Let git handle it, or delete and recreate

---

## Need Help?

If you get stuck, ask GitHub Copilot or visit:
- https://docs.github.com/en/get-started
- https://git-scm.com/book/en/v2
