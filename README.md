# Cooler Availability Alert

This script checks for cooler availability on Rentomojo and Furlenco in Bangalore and sends an email alert when available.

## Step-by-Step Setup

### 1. Get Gmail App Password
- Go to [Google Account Security](https://myaccount.google.com/security)
- Enable 2-Step Verification if not already.
- Go to "Signing in to Google" > "App passwords"
- Select app: "Mail", device: "Other (Cooler Alert)"
- Copy the 16-character password (e.g., abcd-efgh-ijkl-mnop)

### 2. Create GitHub Repository
- Go to [GitHub.com](https://github.com) and sign up/login.
- Click "New repository"
- Name: `cooler-alert` (or anything)
- Make it public or private.
- Do NOT initialize with README (since we have one).
- Click "Create repository"

### 3. Push Code to GitHub
Run these commands in your terminal (in the project folder `/Users/espoma/Desktop/espoma-ml/cooler-alert`):

```
git init
git add .
git commit -m "Add cooler alert script"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/cooler-alert.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

### 4. Set Up Secret on GitHub
- In your GitHub repo, go to Settings > Secrets and variables > Actions
- Click "New repository secret"
- Name: `EMAIL_PASSWORD`
- Value: Paste your app password
- Click "Add secret"

### 5. Enable the Workflow
- Go to Actions tab in your repo.
- The workflow should appear; click to enable if needed.
- It will run every hour automatically.
- You can also run it manually by clicking "Run workflow".

## Local Testing (Optional)

1. Create and activate virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Set environment variable: `export EMAIL_PASSWORD=your_app_password`

3. Run: `python cooler_alert.py`