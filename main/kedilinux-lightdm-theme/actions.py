#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 2.
# See the file http://www.gnu.org/copyleft/gpl.txt.

from pisi.actionsapi import pisitools

def setup():
    pass

def build():
    pass

def install():
    pisitools.insinto("/usr/share/backgrounds/kedi-lightdm", "usr/share/backgrounds/kedi-lightdm/kedi-lightdm-wall.png")
    pisitools.insinto("/usr/share/backgrounds/kedi-lightdm", "usr/share/backgrounds/kedi-lightdm/README")
    pisitools.insinto("/usr/share/lightdm/lightdm-gtk-greeter.conf.d", "usr/share/lightdm/lightdm-gtk-greeter.conf.d/50-kedi.conf")