# Changelog

Newest first.

## 0.2.2 (2026-12-02)
- `-o out/` writes into the folder `out/` (created when missing), as the README says. Before, when the folder did not
  exist, the result was written to a file named `out`. A path without a file extension (`-o results`) is a folder too;
  a path with one (`-o small.pdf`) is the file.

## 0.2.1 (2026-12-02)
- **Security fix.** Calls that carry the API key or the guest cookie no longer follow a redirect. Before, if the API
  address answered with a redirect to another host, the `X-API-Key` header was sent to that host as well. The
  PDFTrusted API does not redirect these calls, and we know of no case where a key was exposed; the fix closes the
  possibility. A redirect is now reported as the error `unexpected_redirect`. Please update.
- The repository moved to the `pdftrusted` GitHub organization (the old address redirects).
- Added SECURITY.md and a licence section in the README.

## 0.2.0 (2026-11-12)
- Local MCP server with six PDF tools for any MCP client.

## 2026-11-09
- First public version: Agent Skills (PDF tools, bank statement to Excel, batch work) and a small Python client.
