/*
 * NeoCalculator - NumOS
 * Copyright (C) 2026 Juan Ramon
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU General Public License for more details.
 */

// GiacHostStubs.cpp — link stubs for KhiCAS console/display symbols that
// live in kdisplay.cc, which every NumOS build excludes (lib/giac/library.json
// srcFilter). kmisc.cc's keytostring/inputline reference these but no included
// TU defines them: paste_clipboard is defined only inside namespace giac there
// (wrong namespace), handle_f5 is behind FX/FXCG, and clip_ymin/lang lived in
// kdisplay.cc. They are console clipboard/localization/display facilities,
// unreachable from NumOS's evaluation paths; empty definitions are safe.
//
// GCC 14's ELF link no longer gc-sections the referring functions, so these
// stubs are required by BOTH firmware and native links.

namespace giac {
int lang = 0;
int handle_f5() { return 0; }
}

// Global (not giac::) as declared in misc.h / dConsole.h.
const char* paste_clipboard() { return ""; }

// misc.h declares this with C linkage; 0 = no top status-area clipping.
extern "C" int clip_ymin = 0;
