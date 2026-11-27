---
topic: "https inspection order"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# https inspection order

<!-- img-text:1 -->[screenshot text omitted]<!-- /img-text:1 -->
#### 🔹 Step 1: Static URL Filter
This is the first and fastest layer.
If a match is found, action is taken immediately:
Block ➜ Show Block Page
Exempt ➜ Skip all other filtering (even FortiGuard!)
✅ Options from image:
Block invalid URLs
Protects against malformed or exploit-style URLs.
E.g., http://example.com/../login.php
URL Filter
Manual entries like block facebook.com, allow training.google.com
Used for hardcoded block/allow rules.
Block malicious URLs discovered by FortiSandbox
Real-time protection against zero-day phishing, C2 URLs, etc.
Content Filter
Keyword match in URL or page content (if proxy mode).
E.g., block any URL containing /proxy/, /chat/, or /upload.php
➡️ Why first?
These rules are high priority, sometimes used to override category filters.
📌 Example: You allow Dropbox via category but want to block just dropbox.com/login.
🔹 Step 2: FortiGuard Category Based Filter
If the URL isn’t blocked or exempted by static filter, FortiGate checks its category (via FortiGuard cloud).
Action types:
Allow, Monitor, Block, Warning, Authenticate
✅ Example actions from the picture:
Local Categories – custom categories you define (e.g., internal dev tools)
Potentially Liable – predefined categories like hacking, gambling, or adult content
📌 Example:
Block Pornography, Gambling
Allow Education, Business
➡️ Common mistake: Not enabling SSL inspection ➜ FortiGuard can't categorize HTTPS URLs ➜ Traffic passes unfiltered
🔹 Step 3: Advanced Filters
These are additional checks for content-based filtering, usually enabled in Proxy Mode only.
✅ Examples in the image under “Proxy Options”:
Restrict Google account usage to specific domains
E.g., only allow @company.com Google logins; block personal Gmail
HTTP POST Action
Block forms (e.g., uploads, logins) ➜ Prevent data exfil or shadow IT use
Remove Java Applets / ActiveX
Legacy content used for exploits or phishing
Strips these from webpages during proxy inspection
➡️ Example:
Block file uploads to we.tl, anonfiles.com, or public forms like Typeform.
🔹 Step 4: Display Page
If everything passed:
User is shown the website content
OR a monitor/log action is taken
OR Warning Page shown (user must click continue)
If anything blocked, they see a block page defined in the Web Filter settings.
