---
topic: "SSL decryption methods"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSL decryption methods

How Fortinet is doing SSL decyption
- SSL certificate inspection
﻿﻿Relies on extracting the FQDN of the URL from either
﻿﻿TLS extension server name indication (SNI)
﻿﻿SSL certificate Subject or SAN fields
﻿﻿Use for web filtering or application control
FortiGate does not decrypt the traffic
- Full SSL inspection
FortiGate acts as a man-in-the middle proxy
Maintains two separate SSL sessions—client-to-FortiGate and FortiGate-to-server
FortiGate encrypts and decrypts packets using its own keys
﻿﻿FortiGate can inspect the traffic
