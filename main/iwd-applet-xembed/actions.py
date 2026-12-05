#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import mesontools
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

def setup():
    options = [
        "-Dtui=disabled",
        "-Dtray=statusicon",
    ]
    mesontools.configure(" ".join(options))

def build():
    mesontools.build()

def install():
    mesontools.install()
    pisitools.rename("/usr/bin/iwd-applet", "iwd-applet-xembed")
    pisitools.remove("/usr/share/applications/org.iwdapplet.IwdApplet.desktop")
    pisitools.removeDir("/etc/xdg")
    pisitools.dodoc("README.md", "LICENSE")
