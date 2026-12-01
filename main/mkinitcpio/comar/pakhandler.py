# -*- coding: utf-8 -*-

import os
import piksemel
import subprocess

FAIL_INITRD = _({
    "en": "Could not build the initramfs for kernel %s.\nRun 'pisi cp' to try again. You can still boot your old kernel.",
    "tr": "%s çekirdeği için initramfs oluşturulamadı.\nYeniden denemek için 'pisi cp' çalıştırın. Eski çekirdeği hâlâ başlatabilirsiniz."
})

def build_image(kver, extra_args, final):
    tmp = final + ".new"
    if os.path.exists(tmp):
        os.remove(tmp)
    result = subprocess.call(["/usr/bin/mkinitcpio", "-k", kver, "-g", tmp] + extra_args)
    if result == 0 and os.path.exists(tmp) and os.path.getsize(tmp) != 0:
        fd = os.open(tmp, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
        os.rename(tmp, final)
        return True
    if os.path.exists(tmp):
        os.remove(tmp)
    return False

def generateinitrd(filepath):
    doc = piksemel.parse(filepath)
    for item in doc.tags("File"):
        path = item.getTagData("Path")
        if path.startswith("lib/modules/"):
            kver = path.split("/")[2]
            subprocess.call(["/sbin/depmod", "-a", kver])
            ok_fallback = build_image(kver, ["-S", "autodetect"], "/boot/initramfs-%s-fallback.img" % kver)
            ok_normal = build_image(kver, ["-c", "/etc/mkinitcpio.conf"], "/boot/initramfs-%s.img" % kver)
            if not ok_normal or not ok_fallback:
                fail(FAIL_INITRD % kver)
            return

def setupPackage(metapath, filepath):
    generateinitrd(filepath)

def cleanupPackage(metapath, filepath):
    pass

def postCleanupPackage(metapath, filepath):
    pass
    


