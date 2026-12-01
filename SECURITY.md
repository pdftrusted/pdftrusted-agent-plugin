# Security

## Reporting a weakness
Write to **support@pdftrusted.com** with the subject "Security". Please do not open a public issue for a weakness
that could put users or their files or keys at risk.

Tell us what you did, what happened and what you expected, with the version and the smallest example that shows it.
Never send a real API key or a private document: a sandbox key (`sk_test_...`) and a made-up file are enough.

We read every report and fix confirmed problems in a new version.

## Supported versions
Fixes go into the newest version. Please update before reporting.

## Secrets
The API key should only ever travel to the API host you configured, and should never appear in a log, an error
message or a file written by this code. If you find a case where it does, that is a security bug: please report it.
