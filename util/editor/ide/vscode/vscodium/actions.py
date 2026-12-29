#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file https://www.gnu.org/licenses/gpl-3.0.txt

from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

WorkDir = "."

def install():
    pisitools.insinto("/usr/lib/codium", "./*")
    shelltools.chmod("%s/usr/lib/codium/chrome-sandbox" % get.installDIR(), 0o4755)
    pisitools.dosym("/usr/lib/codium/bin/codium", "/usr/bin/codium")
    pisitools.dosym("/usr/lib/codium/resources/app/resources/linux/code.png", "/usr/share/pixmaps/vscodium.png")
    pisitools.dosym("/usr/lib/codium/resources/completions/bash/codium", "/usr/share/bash-completion/completions/codium")
    pisitools.dosym("/usr/lib/codium/resources/completions/zsh/_codium", "/usr/share/zsh/site-functions/_codium")
    pisitools.dodoc("resources/app/LICENSE.txt")