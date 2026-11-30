#!/usr/bin/python

import os
import re

THEME = "/boot/grub/themes/kedilinux/theme.txt"
PISI_THEME = 'GRUB_THEME="/usr/share/grub/themes/pisilinux/theme.txt"'

def postInstall(fromVersion, fromRelease, toVersion, toRelease):
    path = "/etc/default/grub"
    if not os.path.isfile(path):
        return
    with open(path) as f:
        old = f.read()
    pisi_line = r'(?m)^' + re.escape(PISI_THEME) + r'$'
    if re.search(pisi_line, old):
        new = re.sub(pisi_line, 'GRUB_THEME="%s"' % THEME, old)
    elif re.search(r'(?m)^GRUB_THEME=', old):
        return
    elif re.search(r'(?m)^#\s*GRUB_THEME=', old):
        new = re.sub(r'(?m)^#\s*GRUB_THEME=.*$', 'GRUB_THEME="%s"' % THEME, old, count=1)
    else:
        new = old.rstrip("\n") + '\nGRUB_THEME="%s"\n' % THEME
    with open(path, "w") as f:
        f.write(new)
    os.environ["PATH"] = "/usr/sbin:/usr/bin:/sbin:/bin"
    if os.path.isfile("/boot/grub2/grub.cfg"):
        os.system("grub2-mkconfig -o /boot/grub2/grub.cfg >/dev/null 2>&1")
