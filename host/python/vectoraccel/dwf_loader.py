"""Locate and bind the documented Digilent WaveForms SDK interface."""

from __future__ import annotations

import ctypes
import ctypes.util
import os
import platform
from pathlib import Path
from typing import Callable, Iterable

from .errors import LibraryNotFoundError, SDKCallError

LibraryLoader = Callable[[str], object]


def _default_candidates() -> tuple[str, ...]:
    if os.name == "nt":
        return (
            r"C:\Program Files\Digilent\WaveForms3\dwf.dll",
            r"C:\Program Files\Digilent\WaveFormsSDK\lib\x64\dwf.dll",
            r"C:\Program Files (x86)\Digilent\WaveFormsSDK\lib\x64\dwf.dll",
            r"C:\Windows\System32\dwf.dll",
        )
    if platform.system() == "Darwin":
        return ("/Library/Frameworks/dwf.framework/dwf", "libdwf.dylib")
    return ("/usr/lib/libdwf.so", "/usr/local/lib/libdwf.so", "libdwf.so")


class DwfLibrary:
    """Typed binding for the small, documented DWF API subset used here."""

    def __init__(self, dll: object, loaded_from: str) -> None:
        self.dll = dll
        self.loaded_from = loaded_from
        self._cached_version: str | None = None
        self._configure_signatures()

    def _configure_signatures(self) -> None:
        c_int_p = ctypes.POINTER(ctypes.c_int)
        signatures = {
            "FDwfGetVersion": ([ctypes.c_char_p], ctypes.c_int),
            "FDwfGetLastErrorMsg": ([ctypes.c_char_p], ctypes.c_int),
            "FDwfEnum": ([ctypes.c_int, c_int_p], ctypes.c_int),
            "FDwfEnumDeviceIsOpened": ([ctypes.c_int, c_int_p], ctypes.c_int),
            "FDwfEnumUserName": ([ctypes.c_int, ctypes.c_char_p], ctypes.c_int),
            "FDwfEnumDeviceName": ([ctypes.c_int, ctypes.c_char_p], ctypes.c_int),
            "FDwfEnumSN": ([ctypes.c_int, ctypes.c_char_p], ctypes.c_int),
            "FDwfDeviceOpen": ([ctypes.c_int, c_int_p], ctypes.c_int),
            "FDwfDeviceClose": ([ctypes.c_int], ctypes.c_int),
        }
        for name, (argtypes, restype) in signatures.items():
            function = getattr(self.dll, name)
            function.argtypes = argtypes
            function.restype = restype

    def last_error(self) -> str:
        message = ctypes.create_string_buffer(512)
        try:
            self.dll.FDwfGetLastErrorMsg(message)
        except Exception as exc:
            return f"WaveForms error message unavailable ({type(exc).__name__})"
        return message.value.decode("utf-8", errors="replace") or "unknown SDK error"

    def version(self) -> str:
        if self._cached_version is not None:
            return self._cached_version
        version = ctypes.create_string_buffer(32)
        if not self.dll.FDwfGetVersion(version):
            raise SDKCallError("FDwfGetVersion", self.last_error())
        self._cached_version = version.value.decode("utf-8", errors="replace")
        return self._cached_version


def load_dwf(
    path: str | os.PathLike[str] | None = None,
    *,
    candidates: Iterable[str] | None = None,
    library_loader: LibraryLoader = ctypes.CDLL,
) -> DwfLibrary:
    """Load ``dwf`` without changing its installation or the DLL search path."""

    explicit = str(path) if path is not None else os.environ.get("DWF_LIBRARY_PATH")
    attempts: list[str] = []
    possible: list[str] = []
    if explicit:
        possible.append(explicit)
    possible.extend(candidates if candidates is not None else _default_candidates())

    discovered = ctypes.util.find_library("dwf")
    if discovered:
        possible.append(discovered)
    possible.append("dwf.dll" if os.name == "nt" else "libdwf.so")

    seen: set[str] = set()
    errors: list[str] = []
    for candidate in possible:
        normalized = os.path.normcase(candidate)
        if normalized in seen:
            continue
        seen.add(normalized)
        attempts.append(candidate)
        is_search_name = Path(candidate).name == candidate
        if not is_search_name and not Path(candidate).is_file():
            continue
        try:
            return DwfLibrary(library_loader(candidate), candidate)
        except (OSError, AttributeError) as exc:
            errors.append(f"{candidate}: {exc}")

    attempted = ", ".join(attempts) or "no candidate paths"
    detail = "; ".join(errors) or "none of the candidate files exist"
    raise LibraryNotFoundError(
        f"Could not load the WaveForms SDK library. Attempted: {attempted}. Details: {detail}"
    )
