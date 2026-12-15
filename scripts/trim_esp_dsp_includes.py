"""Drop unused esp-dsp include paths from firmware compile commands.

Windows CreateProcess caps a command line at 32767 characters. The ESP32-S3
Arduino framework injects ~200 esp-dsp module directories (~15 KB of -I flags)
that no NumOS source uses; TFT_eSPI.cpp crossed the limit and the GCC driver
failed with "CreateProcess: No such file or directory" when starting cc1plus.
No product source includes an esp-dsp header, so dropping these paths is safe.
"""

Import("env")  # noqa: F821 - supplied by PlatformIO/SCons


def trim_esp_dsp(build_env, node):
    cpppath = build_env.get("CPPPATH", [])
    trimmed = [p for p in cpppath if "esp-dsp" not in str(p).replace("\\", "/")]
    if len(trimmed) != len(cpppath):
        build_env.Replace(CPPPATH=trimmed)
    return node


if env.get("PIOPLATFORM") == "espressif32":
    env.AddBuildMiddleware(trim_esp_dsp)
