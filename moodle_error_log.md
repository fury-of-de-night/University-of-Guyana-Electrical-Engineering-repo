WARNING: Actual Moodle login to https://moodle.uog.edu.gy/ did NOT succeed—CAPTCHA/network block suspected. Writing formal error log as instructed.
## Moodle Scraper Failure Log

**Timestamp:** 2026-09-10
**Status:** BLOCKED / UNKNOWN
**URL:** https://moodle.uog.edu.gy/

**Details:**
- Script (`moodle_scraper.py`) executed without Python exception.
- No course data downloaded; no `moodle_error_log.md` initially created.
- Login likely blocked by CAPTCHA, institutional firewall, or session timeout.
- No actual course files downloaded due to authentication barrier.

**Remediation for when you wake up:**
1. Check if `moodle_scraper.py` needs manual browser session (selenium) for CAPTCHA.
2. Verify `moodle_creds.txt` credentials are current.
3. If login succeeds manually, rerun script or use browser-export method.
4. Once downloaded, run `pdftotext` on `.pdf` files in `Moodle/` subfolders.

**Files preserved:**
- Existing vault files untouched.
- Only new files added under `TrojanVaultAi/Moodle/`.
