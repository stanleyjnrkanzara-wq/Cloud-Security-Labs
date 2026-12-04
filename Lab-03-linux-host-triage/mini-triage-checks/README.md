.../com.termux/files $ mkdir -p ~/lab-03-termux
cd ~/lab-03-termux

{
  echo "=== Lab 03 Termux Triage Snapshot ==="
  echo "User: $(whoami)"
  echo "IDs: $(id)"
  echo "Top 10 running processes:"
  ps aux | head -n 10
} > triage_snapshot.txt 2>/dev/null

cat triage_snapshot.txt
=== Lab 03 Termux Triage Snapshot ===
User: u0_a338
IDs: uid=10338(u0_a338) gid=10338(u0_a338) groups=10338(u0_a338),3003(inet),9997(everybody),20338(u0_a338_cache),50338(all_a338),99909997 context=u:r:untrusted_app:s0:c82,c257,c512,c768
Top 10 running processes:
USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
u0_a338  11058  2.0  0.0 2189416 2768 pts/0    R<+   1970   0:00 ps /data/data/com.termux/files/usr/bin/ps aux
u0_a338  11059  2.0  0.0 2291228 3780 pts/0    S<+   1970   0:00 head /data/data/com.termux/files/usr/bin/head -n 10
u0_a338  24853  0.0  0.0 2260880 3972 pts/0    S<s   1970   0:04 /data/data/com.termux/files/usr/bin/bash /data/data/com.termux/files/usr/bin/bash -l
