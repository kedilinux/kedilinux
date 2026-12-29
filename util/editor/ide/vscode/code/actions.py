#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

WorkDir = "vscode-%s" % get.srcVERSION()

def setup ():
    pass

def build():
    shelltools.export("HOME", get.workDIR())
    # Uncomment if the build fails
    # shelltools.export("NODE_OPTIONS", "--max-old-space-size=8192")
    shelltools.export("VSCODE_SKIP_NODE_VERSION_CHECK", "1")
    shelltools.system("git init -q")
    shelltools.system("npx -y pnpm@12.26.0 install --frozen-lockfile")
    shelltools.system("npx -y pnpm@12.26.0 run gulp vscode-linux-x64-min")

def install():
    pisitools.insinto("/usr/lib/code-oss", "../VSCode-linux-x64/*")
    pisitools.dosym("/usr/lib/code-oss/bin/code-oss", "/usr/bin/code-oss")
    pisitools.dodoc("LICENSE.txt", "README.md")
    pisitools.dosym("/usr/lib/code-oss/resources/app/resources/linux/code.png", "/usr/share/pixmaps/code-oss.png")
    pisitools.dosym("/usr/lib/code-oss/bin/code-oss", "/usr/bin/code")
    pisitools.dosym("/usr/lib/code-oss/bin/code-oss", "/usr/bin/vscode")
