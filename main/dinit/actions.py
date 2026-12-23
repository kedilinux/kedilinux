from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

def setup():
    shelltools.export("CXXFLAGS", "%s -std=c++11" % get.CXXFLAGS())
    autotools.rawConfigure("--prefix=/usr \
                            --sbindir=/sbin \
                            --shutdown-prefix=dinit- \
                            --disable-strip")
def build():
    autotools.make()

def install():
    autotools.rawInstall("DESTDIR=%s" % get.installDIR())
    pisitools.dodoc("LICENSE", "README.md", "NEWS")