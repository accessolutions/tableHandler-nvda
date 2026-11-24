# globalPlugins/tableHandler/brailleCompat.py
# -*- coding: utf-8 -*-

# This file is part of Table Handler for NVDA.
# Copyright (C) 2020-2026 Accessolutions (https://accessolutions.fr)
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# See the file COPYING.txt at the root of this distribution for more details.

"""Braille names, wherever the running version of NVDA defines them.

NVDA 2025.1 split the `braille` module into submodules. The former names still
work but are deprecated, and each use writes a warning in the log.
"""

__author__ = "Julien Cochuyt <j.cochuyt@accessolutions.fr>"
__license__ = "GPL"


import importlib

import braille


def _get(name, moduleName):
	try:
		return getattr(importlib.import_module(moduleName), name)
	except (ImportError, AttributeError):
		# NVDA < 2025.1
		return getattr(braille, name)


BrailleBuffer = _get("BrailleBuffer", "braille.buffers")
BrailleDisplayGesture = _get("BrailleDisplayGesture", "braille.display.gesture")
CONTEXTPRES_CHANGEDCONTEXT = _get("CONTEXTPRES_CHANGEDCONTEXT", "braille.constants")
NVDAObjectRegion = _get("NVDAObjectRegion", "braille.regions.NVDAObject")
Region = _get("Region", "braille.regions.base")
SELECTION_SHAPE = _get("SELECTION_SHAPE", "braille.constants")
TextInfoRegion = _get("TextInfoRegion", "braille.regions.textInfo")
