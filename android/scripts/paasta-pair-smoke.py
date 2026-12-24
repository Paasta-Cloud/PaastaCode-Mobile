"""Confirm the native pairing dialog on the emulator, without logging its link."""
import re
import subprocess
import time
import xml.etree.ElementTree as ET


def adb(*args):
    return subprocess.check_output(["adb", "shell", *args], text=True)


for _ in range(2):
    try:
        adb("uiautomator", "dump", "/sdcard/paasta-ui.xml")
        nodes = ET.fromstring(adb("cat", "/sdcard/paasta-ui.xml"))
    except (subprocess.CalledProcessError, ET.ParseError):
        time.sleep(1)
        continue
    for node in nodes.iter("node"):
        if node.attrib.get("text") == "Pair" and node.attrib.get("enabled") == "true":
            x1, y1, x2, y2 = map(int, re.findall(r"\d+", node.attrib["bounds"]))
            adb("input", "tap", str((x1 + x2) // 2), str((y1 + y2) // 2))
            raise SystemExit(0)
    time.sleep(1)
# The continuously animated onboarding can return a null accessibility root.
# This smoke test provisions a 1080x2400 Pixel 6, where the dialog button is below the message.
if "Physical size: 1080x2400" not in adb("wm", "size"):
    raise SystemExit("Native pairing confirmation did not appear")
adb("input", "tap", "821", "1368")
