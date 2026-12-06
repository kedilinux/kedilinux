#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import pisitools

def setup():
    pass

def build():
    pass

def install():
    pisitools.dobin("app-select")
    pisitools.insinto("/usr/share/app-select", "app-select.conf")
    pisitools.insinto("/usr/share/applications", "app-select.desktop")
    pisitools.insinto("/usr/lib/app-select", "lib-app-select/*")
    pisitools.insinto("/usr/share/locale", "locale/*")
    pisitools.dodoc("README.md", "LICENSE")