# 📤 STEP-BY-STEP: Push to GitHub

## ⚠️ You Need Git First

Git is not installed on your system. Follow these steps:

---

## **STEP 1: Download and Install Git**

1. Go to: **https://git-scm.com/download/win**
2. Click the download button (should auto-start)
3. Run the installer (`Git-2.xx.x-64-bit.exe`)
4. Click through the installation (all defaults are fine)
5. **Restart your terminal** after installation

---

## **STEP 2: Verify Git Installation**

Open PowerShell and run:
```powershell
git --version
```

You should see: `git version 2.xx.x...`

---

## **STEP 3: Configure Git User**

```powershell
git config --global user.name "Your Full Name"
git config --global user.email "your.email@gmail.com"
```

Example:
```powershell
git config --global user.name "John Doe"
git config --global user.email "john.doe@gmail.com"
```

---

## **STEP 4: Navigate to Your Project**

```powershell
cd c:\Users\Lenovo\Desktop\Ai-hackathon
```

---

## **STEP 5: Initialize Git Repository**

```powershell
git init
```

---

## **STEP 6: Add All Files**

```powershell
git add .
```

Check what will be added:
```powershell
git status
```

---

## **STEP 7: Create Initial Commit**

```powershell
git commit -m "Initial commit: AI-Generated Voice Detection System"
```

---

## **STEP 8: Create Repository on GitHub**

1. Go to **https://github.com/new**
2. **Repository name**: `ai-voice-detection`
3. **Description**: `AI-Generated Voice Detection System - Multi-language voice detection API`
4. Choose **Public**
5. **Don't** add README (you already have one)
6. Click **Create repository**

GitHub will show you commands to run. Copy the lines that look like:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-voice-detection.git
git push -u origin main
```

---

## **STEP 9: Push to GitHub**

Paste and run the commands from GitHub:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-voice-detection.git
git push -u origin main
```

**Replace `YOUR_USERNAME`** with your actual GitHub username!

---

## **STEP 10: Enter Your GitHub Credentials**

GitHub will ask for credentials. You have two options:

### **Option A: Use Personal Access Token** ⭐ Recommended

1. Go to: **https://github.com/settings/tokens**
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Enter name: `ai-voice-token`
4. Check **"repo"** checkbox
5. Scroll down and click **"Generate token"**
6. **Copy the token** (it won't show again!)
7. When git asks for password, paste the token

### **Option B: Use GitHub CLI**

```powershell
# Download from: https://cli.github.com
# Or: choco install gh (if you have admin)

gh auth login
# Follow the prompts
```

---

## **ALL COMMANDS IN ONE GO**

After installing Git, just run this:

```powershell
cd c:\Users\Lenovo\Desktop\Ai-hackathon

git config --global user.name "Your Name"
git config --global user.email "your.email@gmail.com"

git init
git add .
git commit -m "Initial commit: AI-Generated Voice Detection System"

git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-voice-detection.git
git push -u origin main
```

Replace:
- `Your Name` - Your name
- `your.email@gmail.com` - Your email
- `YOUR_USERNAME` - Your GitHub username

---

## **✅ Done!**

Your code is now on GitHub at:
```
https://github.com/YOUR_USERNAME/ai-voice-detection
```

---

## **Common Issues**

**"git: command not found"**
→ Git not installed or terminal not restarted

**"fatal: not a git repository"**
→ Run `git init` first

**"fatal: error reading /path/to/repository"**
→ Try: `git status` to see current state

**"Authentication failed"**
→ Use Personal Access Token (see Step 10, Option A)

---

## **Next Steps**

1. Download and install Git from: **https://git-scm.com/download/win**
2. Restart your terminal
3. Run the commands above
4. Share your GitHub link!

---

**Questions? Let me know!**
