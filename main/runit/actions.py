from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools

WorkDir = "admin/runit-2.3.1"

def build():
    shelltools.cd("src")
    autotools.make()

def install():
    for name in ("runit", "runit-init"):
        pisitools.dosbin("src/%s" % name, "/sbin")

    for name in ("chpst", "runsv", "runsvchdir", "runsvdir", "sv", "svlogd", "utmpset"):
        pisitools.dobin("src/%s" % name)

    pisitools.doman("man/*.8")
    pisitools.dodoc("package/COPYING", "package/CHANGES")