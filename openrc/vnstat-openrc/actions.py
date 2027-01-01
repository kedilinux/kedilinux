#!/usr/bin/python
# -*- coding: utf-8 -*-

from pisi.actionsapi import pisitools

def setup():
    pass

def build():
    pass

def install():
    pisitools.doexe("vnstatd.initd", "/etc/init.d")
    pisitools.rename("/etc/init.d/vnstatd.initd", "vnstatd")
