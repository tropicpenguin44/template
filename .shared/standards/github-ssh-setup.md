# GitHub SSH Auth And Commit Signing

Use this workflow when the adopted project is hosted on GitHub and contributors want SSH-based Git authentication plus GitHub-verified SSH commit signing.

## 1. Create An SSH Key Pair

From PowerShell, generate a dedicated GitHub key under the user's `.ssh` folder:

```powershell
ssh-keygen -q -t ed25519 -C "<github-email>" -f $HOME\.ssh\id_ed25519_github -N '""'
```

This creates:

- private key: `$HOME\.ssh\id_ed25519_github`
- public key: `$HOME\.ssh\id_ed25519_github.pub`

## 2. Add The Key To GitHub For Authentication

Open [https://github.com/settings/keys](https://github.com/settings/keys) and add the public key as an SSH authentication key.

If the repo lives in a GitHub organization with SAML SSO enforcement, authorize that SSH key for the organization after adding it.

## 3. Add The Same Key As A Signing Key

On the same GitHub keys page, add the same public key again as an SSH signing key so GitHub can mark signed commits as `Verified`.

If the GitHub UI separates authentication and signing keys, both entries are needed: one for Git transport and one for commit verification.

## 4. Configure SSH On The Local Machine

Create or update `$HOME\.ssh\config` with a GitHub host entry:

```text
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_github
    IdentitiesOnly yes
```

This makes Git use the dedicated GitHub SSH key automatically.

## 5. Switch The Repo Remote From HTTPS To SSH

Inside the repo, point `origin` at the SSH remote:

```powershell
git remote set-url origin git@github.com:<owner>/<repo>.git
```

Verify it with:

```powershell
git remote -v
```

The remote should now show `git@github.com:<owner>/<repo>.git` for fetch and push.

## 6. Configure Git For SSH Commit Signing

Enable SSH signing in Git:

```powershell
git config --global gpg.format ssh
git config --global user.signingkey "$HOME/.ssh/id_ed25519_github.pub"
git config --global commit.gpgsign true
```

If the adopted project wants the setting only for one repo, use repo-local `git config` commands instead of `--global`.

## 7. Use A GitHub-Recognized Commit Email

Commit verification requires a committer email that GitHub can associate with the active account.

Before rewriting or creating commits, confirm that the repo is using an email that is verified on that GitHub account:

```powershell
git config user.email
```

If needed, set the repo-local email explicitly:

```powershell
git config user.email "<verified-github-email>"
```

For enterprise-managed accounts, the verified work email or the enterprise-approved commit identity must match what GitHub recognizes for that account.

## 8. Recreate Unsigned Or Misidentified Commits

If earlier commits were created before SSH signing or before the correct GitHub email was configured, rewrite them so GitHub re-evaluates them with the correct signature and identity.

For a feature branch based on `develop`, a common pattern is:

```powershell
git rebase origin/develop --exec "git commit --amend --no-edit --reset-author -S"
```

Then push the rewritten history:

```powershell
git push --force-with-lease origin HEAD:<branch-name>
```

## 9. Verify In GitHub

After pushing, refresh the commit or PR page in GitHub and confirm the commits show `Verified`.

If commits still show `Unverified`, check these first:

- the SSH public key was added as a signing key, not only an authentication key
- the SSH key was authorized for the GitHub organization if SAML SSO is enforced
- the commit email is verified and recognized by the active GitHub account
- the commits were recreated after the signing key and commit email were configured correctly

## 10. Expected Outcome

Once this setup is complete:

- Git push and fetch should use SSH instead of GitHub HTTPS credential prompts
- signed commits should be eligible for GitHub `Verified` status
- future feature branches can reuse the same SSH auth and signing setup
