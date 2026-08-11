"""Safe host-side support for the AD2 VectorAccel research project."""

from .device import AD2Device, DeviceInfo
from .dwf_loader import DwfLibrary, load_dwf
from .errors import (
    DeviceAlreadyInUseError,
    DeviceNotOpenError,
    DwfError,
    LibraryNotFoundError,
    NoConnectedDeviceError,
    SDKCallError,
)

__all__ = [
    "AD2Device",
    "DeviceInfo",
    "DwfLibrary",
    "DeviceAlreadyInUseError",
    "DeviceNotOpenError",
    "DwfError",
    "LibraryNotFoundError",
    "NoConnectedDeviceError",
    "SDKCallError",
    "load_dwf",
]

__version__ = "0.1.0"

