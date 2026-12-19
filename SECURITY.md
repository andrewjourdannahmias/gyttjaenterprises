# Security Policy

## Supported version

Security fixes apply to the latest version on the `main` branch and the current deployment at https://gyttjaenterprises.com/. Older commits are not maintained.

## Report a vulnerability

Use [GitHub's private vulnerability reporting form](https://github.com/andrewjourdannahmias/gyttjaenterprises/security/advisories/new). If that form is unavailable, email inquiry@gyttjaenterprises.com with the subject "Security report: Gyttja Enterprises".

Please include the affected URL or file, steps to reproduce, expected and observed behavior, and potential impact. Remove credentials and personal data from screenshots and examples. Do not publish security details in a public issue.

The maintainer will review reports as availability permits. No response deadline or bounty is promised. Coordinate public disclosure with the maintainer after a fix is available.

## Scope

This repository contains a static GitHub Pages website with client-side JavaScript and no application database, account system, or server-side contact endpoint. The quote form opens a draft in the visitor's email application.

Report issues in this site's code or configuration here. Report issues in GitHub, Google Fonts, or linked research sites to those providers. Test only resources you own or are authorized to test; avoid disruption and access to other people's information.

## Maintainer guidance

Never commit passwords, tokens, private keys, or personal information. Keep GitHub secret scanning and push protection enabled. If a credential is exposed, revoke or rotate it immediately; deleting a file alone does not remove it from Git history. Review third-party changes and preserve HTTPS enforcement.

## Workflow safeguards

Repository workflows use reviewed action releases pinned to full commit SHAs,
read-only repository permissions for checks, and explicit job timeouts. Checkout
does not persist credentials. Dependabot proposes weekly action updates; review
them before merging. Deployment permissions are granted only where needed. CodeQL security analysis
has a separate job with permission to upload security results; it scans Actions,
JavaScript, and Python where present on pull requests, main, and a weekly schedule.

The Static site and input safety job runs the existing repository checks on pull requests and pushes to main.

GitHub-hosted workflow logs remain subject to retention and deletion permissions.
These workflow safeguards do not create an immutable external log archive or an
automatic anomaly-based token revocation service. Keep credentials narrowly scoped
and revoke exposed credentials promptly. VS Code extension enforcement belongs in
application or managed-device policy, not repository extension recommendations.
