#!/usr/bin/python
# -*- coding: utf-8 -*-

from pisi.actionsapi import pisitools

def setup():
    pass

def build():
    pass

def install():
    pisitools.doexe("avahi-daemon", "/etc/init.d")
    pisitools.doexe("avahi-dnsconfd", "/etc/init.d")
