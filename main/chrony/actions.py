#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import pisitools
from pisi.actionsapi import autotools
from pisi.actionsapi import get

def setup():
    autotools.rawConfigure(
        "--prefix=/usr "
        "--sysconfdir=/etc/chrony "
        "--localstatedir=/var "
        "--chronyrundir=/run/chrony "
        "--chronyvardir=/var/lib/chrony "
        "--with-pidfile=/run/chrony/chronyd.pid "
        "--with-user=ntp "
        "--with-hwclockfile=/etc/adjtime "
        "--enable-scfilter "
        "--disable-nts "
        "--without-nettle "
        "--without-gnutls "
        "--without-nss "
        "--without-tomcrypt "
    )
def build():
    autotools.make()

def install():
    autotools.rawInstall("DESTDIR=%s" % get.installDIR())
    pisitools.dodir("/var/lib/chrony")
    pisitools.dodoc("README", "COPYING")
