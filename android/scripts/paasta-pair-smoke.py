"""Confirm the native pairing dialog on the emulator, without logging its link."""
import re
import subprocess
import time
import xml.etree.ElementTree as ET


def adb(*args):
    return subprocess.check_output(["adb", "shell", *args], text=True)


for _ in range(25):
    adb("uiautomator", "dump", "/sdcard/paasta-ui.xml")
    nodes = ET.fromstring(adb("cat", "/sdcard/paasta-ui.xml"))
    for node in nodes.iter("node"):
        if node.attrib.get("text") == "Pair" and node.attrib.get("enabled") == "true":
            x1, y1, x2, y2 = map(int, re.findall(r"\d+", node.attrib["bounds"]))
            adb("input", "tap", str((x1 + x2) // 2), str((y1 + y2) // 2))
            raise SystemExit(0)
    time.sleep(1)
raise SystemExit("Native pairing confirmation did not appear")
