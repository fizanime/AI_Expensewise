# Security Guidelines

## Environment Variables

This project uses environment variables to manage sensitive information. **Never commit API keys or secrets to the repository.**

### Setup Instructions

1. **Copy the example environment file:**
   ```bash
   cp .env.example .env
   ```

2. **Add your actual values to `.env`:**
   - `OPENAI_API_KEY`: Your OpenAI API key (get from https://platform.openai.com/api-keys)
   - `SECRET_KEY`: Generate a secure random key for Flask sessions
   - Other sensitive configuration values

3. **Verify `.env` is in `.gitignore`:**
   - The `.env` file should NEVER be committed to GitHub
   - Check that `.gitignore` includes `.env`

### Generating a Secure SECRET_KEY

```python
import secrets
print(secrets.token_hex(32))
```

Or using command line:
```bash
# On Linux/Mac
openssl rand -hex 32

# On Windows PowerShell
[System.BitConverter]::ToString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
```

## Security Best Practices

1. **Never hardcode secrets** in your code
2. **Use `.env` files** for local development (not committed to Git)
3. **Use environment variables** for production deployments
4. **Rotate API keys** periodically
5. **Use separate API keys** for development and production
6. **Review `.gitignore`** before pushing to ensure no secrets are exposed

## Accidentally Committed a Secret?

If you accidentally committed an API key:

1. **Immediately revoke the key** in your provider's console
2. **Generate a new key**
3. **Remove from Git history:**
   ```bash
   git rm --cached .env
   git commit --amend
   git push --force-with-lease
   ```

## GitHub Repository Setup

- Set repository to **Private** initially if possible
- Use GitHub Secrets for CI/CD workflows (if applicable)
- Enable branch protection rules
- Review contributors' permissions
