"""Exception hierarchy for WaveForms SDK host operations."""


class DwfError(RuntimeError):
    """Base class for VectorAccel WaveForms errors."""


class LibraryNotFoundError(DwfError):
    """Raised when the WaveForms SDK shared library cannot be loaded."""


class SDKCallError(DwfError):
    """Raised when a documented WaveForms SDK function reports failure."""

    def __init__(self, operation: str, detail: str) -> None:
        self.operation = operation
        self.detail = detail
        super().__init__(f"{operation} failed: {detail}")


class NoConnectedDeviceError(DwfError):
    """Raised when no compatible target device is connected."""


class DeviceAlreadyInUseError(DwfError):
    """Raised when WaveForms reports that a device is already open."""


class DeviceNotOpenError(DwfError):
    """Raised when an operation requires an open SDK session."""

