"""Make Arduino-ESP32's built-in FS.h visible to every firmware TU.

Arduino-ESP32 3.3.12's bundled LittleFS declares no ``depends=FS`` in its
library.properties, so PlatformIO's LDF compiles LittleFS.cpp without the FS
library's src/ on the include path and ``#include "FS.h"`` fails. Add that
framework path explicitly (dynamically resolved, no version hardcoding).
Firmware-only; the native emulator never loads this script.
"""

import os

Import("env")  # noqa: F821 - supplied by PlatformIO/SCons

if env.get("PIOPLATFORM") == "espressif32":
    core_dir = env.get("PROJECT_CORE_DIR", "")
    fw = env.PioPlatform().get_package_dir("framework-arduinoespressif32")
    candidates = [os.path.join(fw, "libraries", "FS", "src")]
    if core_dir:
        candidates.append(
            os.path.join(
                core_dir, "packages", "framework-arduinoespressif32",
                "libraries", "FS", "src",
            )
        )
    for path in candidates:
        if os.path.isfile(os.path.join(path, "FS.h")):
            if path not in env.get("CPPPATH", []):
                env.Append(CPPPATH=[path])
            break
