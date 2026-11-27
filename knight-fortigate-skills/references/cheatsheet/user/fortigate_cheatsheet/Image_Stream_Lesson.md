---
topic: "Image Stream Lesson"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Image Stream Lesson

eep Dive into Image Streams with Examples
🧠 Problem: Tags are Not Reliable
Let’s say you deploy a pod using this image:
quay.io/keycloak/keycloak:20.0.2
🧨 A few days later, the vendor silently pushes a different version to the same tag (:20.0.2).
When your pod is recreated or scaled, the new pods may use a different image!
➡️ This causes:
Inconsistent behavior
Hard-to-trace bugs
Impossible rollbacks
✅ Solution: OpenShift Image Streams
An Image Stream (IS) is an OpenShift-native abstraction layer over external images.
Think of it like a "controlled pointer" to an image.
It gives you:
- Version tracking (via SHA IDs)
- Rollback history
- Local registry caching
- Stable short name references
- Optional scheduled updates
🔁 Image Stream Tag (ISTag)
Each image stream can have multiple tags (e.g., keycloak:20.0, keycloak:19.0) just like Docker images — but OpenShift tracks the image SHA behind each tag.
Example:
oc describe is keycloak
You might see:
20.0
tagged from quay.io/keycloak/keycloak:20.0.3
* quay.io/keycloak/keycloak@sha256:c167...62e9   ← Current image ID
quay.io/keycloak/keycloak@sha256:5569...b311   ← Previous image
➡️ This tag history allows rollback to previous image versions, even if the original image registry is updated.
🏗️ Use Cases
Scenario	How Image Streams Help
Dev pushes broken image to tag	OpenShift keeps old SHA, you can roll back safely
Public registry gets throttled or goes offline	Use pull-through cache via internal registry
Need to switch to a secure vendor	Just update the image stream tag — no need to update deployments
CI/CD needs reproducible builds	Always deploy using SHA version from image stream tag history
💡 Example Workflow
Create Image Stream:
oc create is keycloak
Add a tag:
oc create istag keycloak:20.0 --from-image quay.io/keycloak/keycloak:20.0.3
Enable pull-through cache:
oc tag quay.io/keycloak/keycloak:20.0.3 keycloak:20.0 --reference-policy local
Enable automatic updates (optional):
oc tag quay.io/keycloak/keycloak:20.0.3 keycloak:20.0 --scheduled
Enable image lookup:
oc set image-lookup keycloak
Deploy with short name:
oc create deployment mykeycloak --image=keycloak:20.0
📦 Where the Real Power Comes In:
Image streams help with controlled scaling:
You deployed 2 pods with image keycloak:20.0.3
A week later, vendor updates the tag — but your image stream still points to the old SHA
You scale to 10 pods — OpenShift still uses the original image ID! ✅ Reproducibility ensured!
