"""claim(f): this process draws picture f (a lock file beside it), False when another living process already does.
A lock holds the process number + the machine's start id: when a process dies or the machine restarts, its lock no longer counts
(M22R, Dec 25 2026: two pictures stayed missing after an overnight stop because of old locks). Empty locks (headfix.py) always count."""
import os
def boot():
    try: return open('/proc/sys/kernel/random/boot_id').read().strip()
    except OSError: return ''
def dead(l):
    try: pid, b = (open(l).read().split() + ['', ''])[:2]
    except OSError: return False
    if not pid: return False
    if b != boot(): return True
    try: os.kill(int(pid), 0); return False
    except ProcessLookupError: return True
    except PermissionError: return False
def claim(f):
    l = f + '.lock'; t = '%s.%d' % (l, os.getpid())
    with open(t, 'w') as o: o.write('%d %s' % (os.getpid(), boot()))   # the text is in the file before the lock appears
    try:
        for k in range(2):
            try: os.link(t, l); return True
            except FileExistsError:
                if k or not dead(l): return False
                try: os.replace(l, t + 'old'); os.remove(t + 'old')
                except OSError: return False
    finally: os.remove(t)
