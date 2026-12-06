#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 2.
# See the file http://www.gnu.org/copyleft/gpl.txt.

from pisi.actionsapi import pisitools
from pisi.actionsapi import get

def setup():
    pass

def build():
    pass

WorkDir = "kedi-desktop-icewm"

def install():
    pisitools.insinto("/etc/icewm", ".icewm/*")
    pisitools.doexe(".icewm/startup", "/etc/icewm")
    pisitools.insinto("/usr/share/backgrounds/kedi", "Wallpapers/*")
    pisitools.insinto("/usr/share/themes", "usr/share/themes/Kedi-dark")
    pisitools.dosed("%s/etc/icewm/prefoverride" % get.installDIR(), "~/Wallpapers/", "/usr/share/backgrounds/kedi/")
