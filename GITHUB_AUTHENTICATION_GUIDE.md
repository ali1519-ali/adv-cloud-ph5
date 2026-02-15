# GitHub Authentication Guide

## Important Security Notice
Never share your GitHub username and password directly in plain text. The secure way to authenticate with GitHub for Git operations is using a Personal Access Token (PAT).

## Creating a Personal Access Token

1. Go to GitHub.com and log in to your account
2. Click on your profile picture in the top-right corner
3. Select "Settings"
4. In the left sidebar, click "Developer settings"
5. Click "Personal access tokens" > "Tokens (classic)" or "Fine-grained tokens"
6. Click "Generate new token"
7. Give your token a descriptive name (e.g., "Git Operations")
8. Select the scopes/permissions you need (for basic Git operations, select "repo")
9. Click "Generate token"
10. Copy the generated token (treat this like a password)

## Using the Personal Access Token

Instead of using your password, use the generated token when Git prompts for a password:

```bash
git clone https://github.com/ali1519-ali/advance-cloud-phase5.git
# When prompted for username, enter: ali1519-ali
# When prompted for password, enter your PAT (Personal Access Token)
```

## Configuring Git Credential Helper (Recommended)

To avoid repeatedly entering credentials:

```bash
git config --global credential.helper store
```

This will securely store your credentials after the first use.

## Alternative: Using Token in URL (Less Secure)

For one-time operations, you can embed the token in the URL:

```bash
git clone https://<token>@github.com/ali1519-ali/advance-cloud-phase5.git
```

Replace `<token>` with your Personal Access Token.

## Steps to Upload Your Files

1. Navigate to your project directory:
```bash
cd "C:\Users\LAPTOP WORLD\Desktop\Advanced-Cloud-Deployment-main"
```

2. Add all files:
```bash
git add .
```

3. Commit your changes:
```bash
git commit -m "Initial commit: Advanced Cloud Deployment Todo Application"
```

4. Push to GitHub:
```bash
git push -u origin main
```

When prompted for credentials, use:
- Username: `ali1519-ali`
- Password: Your Personal Access Token (not your actual password)

## Security Best Practices

1. Never hardcode credentials in your code
2. Add sensitive files to `.gitignore` to prevent accidental commits
3. Revoke tokens you no longer need
4. Use tokens with minimal required permissions
5. Regularly rotate your tokens

## Troubleshooting

If you're still having authentication issues:

1. Verify your Personal Access Token has the correct scopes
2. Check that you're using the token instead of your password
3. Ensure your repository URL is correct
4. Try clearing your stored credentials:
```bash
git config --unset credential.helper
```
Then retry with the credential helper setup.