---
topic: "displays all mounted file systems"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# displays all mounted file systems

1. Purpose of the Command
The diagnose system print df command displays all mounted file systems on your FortiManager.
Adding the -h flag (human readable) shows sizes in GB/MB, which is easier to read.
2. Why This Matters
Troubleshooting disk space issues: If your FortiManager is acting strange, slow, or not saving configs, disk space may be the problem!
Diagnosing incorrect partitioning: If a partition is too small or filling up too fast, you’ll see it here.
Preventing outages: Running out of disk space can cause logging to stop, configs to fail, or even system crashes.
3. How to Use It
```
diagnose system print df -h
```
This is similar to the Linux/Unix df -h command.
You’ll see columns for filesystem, size, used, available, use%, and mount point.
4. Interpreting the Output
Example:
Filesystem         Size    Used  Available  Use%  Mounted on
rootfs             1.9G  938.0M   1000.5M   48%  /
/dev/vda1        983.9M  294.9M    689.0M   30%  /data
/dev/mdvg/mdlv    49.0G   22.9G     26.0G   47%  /var
/dev/mdvg/mdlv    49.0G   22.9G     26.0G   47%  /drive0
/dev/mdvg/mdlv    49.0G   22.9G     26.0G   47%  /Storage
/dev/loop0         8.7M   97.0K      8.1M    1%  /var/dm/tcl-root
  Use%: This is the most critical column for troubleshooting!
If anything is at 90% or higher, you’re at risk of running out of disk.
If /var, /, or /data are full, your FortiManager may stop working correctly.
  Mounted on: Tells you what that disk/partition is used for.
