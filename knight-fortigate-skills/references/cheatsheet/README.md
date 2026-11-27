---
topic: author cheat sheets
---

`user/` holds the author's own field notes and lab guides: short troubleshooting cheat sheets (`Forti_Troubleshoot/`, `fortigate_cheatsheet/`) and long
step-by-step lab guides (`m_cheatsheet_Fortigate_Cheatsheet/`). They are the skill's level 1 source (`search_docs.py "<terms>" --book cheatsheet`,
cited as `[REF cheatsheet <file>]`) and win over the vendor books when the two disagree: the skill reports the disagreement instead of changing the note.

What was removed or anonymised before this package was published:
- Screenshots are not included. Their transcribed text stays in the notes between `<!-- img-text:N -->` and `<!-- /img-text:N -->`; transcriptions of Fortinet slides
  and documentation pages were removed (`[screenshot text omitted]`).
- Passwords and encrypted secrets are `<password>` or `<REDACTED>`. Public IP addresses are replaced by documentation addresses (203.0.113.x, 198.51.100.x),
  MAC addresses and serial numbers by made-up values, and the author's domain, lab names and user names by `example.com`, `lab.local`, `Lab-VDOM1`, `user1`, `user2`.
  Private lab addresses (10.x, 172.16-31.x, 192.168.x) are unchanged: treat them as examples.
- Two notes that are not about FortiGate were left out.

How to read them:
- `[UNREADABLE]` is a part of an image that could not be read: treat it as unknown.
- These are notes from labs on specific FortiOS versions, not vendor documentation. Treat any command in them as `[UNVERIFIED]` until `check_cli.py` or the device confirms it.

Adding your own notes: put .docx files in a folder and run `python -I scripts/ingest_cheatsheet.py <folder> <skill_dir>` (needs `python-docx`). It converts them and rebuilds the index.
