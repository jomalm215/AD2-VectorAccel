"""Safe device lifecycle operations using only documented DWF calls."""

from __future__ import annotations

import ctypes
from dataclasses import dataclass
import logging
from typing import Self

from .dwf_loader import DwfLibrary, load_dwf
from .errors import DeviceAlreadyInUseError, NoConnectedDeviceError, SDKCallError
from .logging_utils import log_event

ENUMFILTER_ALL = 0
INVALID_HANDLE = 0


@dataclass(frozen=True, slots=True)
class DeviceInfo:
    index: int
    model: str
    serial: str
    user_name: str
    is_opened: bool


def _decode(buffer: ctypes.Array[ctypes.c_char]) -> str:
    return buffer.value.decode("utf-8", errors="replace")


class AD2Device:
    """A narrow, output-free WaveForms SDK session.

    Construction and enumeration do not open hardware. ``open`` invokes only
    ``FDwfDeviceOpen``; ``close`` invokes only ``FDwfDeviceClose``. No
    instrument configuration or output function is bound by this package.
    """

    def __init__(
        self,
        sdk: DwfLibrary,
        info: DeviceInfo,
        *,
        logger: logging.Logger | None = None,
    ) -> None:
        self._sdk = sdk
        self.info = info
        self._logger = logger
        self._handle = ctypes.c_int(INVALID_HANDLE)
        self._sdk_version: str | None = None

    @property
    def model(self) -> str:
        return self.info.model

    @property
    def serial(self) -> str:
        return self.info.serial

    @property
    def user_name(self) -> str:
        return self.info.user_name

    @property
    def is_open(self) -> bool:
        return self._handle.value != INVALID_HANDLE

    @property
    def handle(self) -> int:
        """Numeric SDK handle, exposed for diagnostics but not instrument I/O."""

        return self._handle.value

    @property
    def sdk_version(self) -> str:
        if self._sdk_version is None:
            self._sdk_version = self._sdk.version()
        return self._sdk_version

    @classmethod
    def enumerate(
        cls,
        sdk: DwfLibrary | None = None,
        *,
        logger: logging.Logger | None = None,
    ) -> list[DeviceInfo]:
        sdk = sdk or load_dwf()
        version: str | None = None
        try:
            version = sdk.version()
            count = ctypes.c_int()
            if not sdk.dll.FDwfEnum(ctypes.c_int(ENUMFILTER_ALL), ctypes.byref(count)):
                raise SDKCallError("FDwfEnum", sdk.last_error())

            devices: list[DeviceInfo] = []
            for index in range(count.value):
                name = ctypes.create_string_buffer(32)
                serial = ctypes.create_string_buffer(32)
                user_name = ctypes.create_string_buffer(32)
                is_opened = ctypes.c_int()
                calls = (
                    ("FDwfEnumDeviceName", sdk.dll.FDwfEnumDeviceName, name),
                    ("FDwfEnumSN", sdk.dll.FDwfEnumSN, serial),
                    ("FDwfEnumUserName", sdk.dll.FDwfEnumUserName, user_name),
                    (
                        "FDwfEnumDeviceIsOpened",
                        sdk.dll.FDwfEnumDeviceIsOpened,
                        ctypes.byref(is_opened),
                    ),
                )
                for operation, function, output in calls:
                    if not function(ctypes.c_int(index), output):
                        raise SDKCallError(operation, sdk.last_error())
                devices.append(
                    DeviceInfo(
                        index=index,
                        model=_decode(name),
                        serial=_decode(serial),
                        user_name=_decode(user_name),
                        is_opened=bool(is_opened.value),
                    )
                )
            log_event(
                logger,
                operation="enumerate",
                status="PASS",
                sdk_version=version,
                device_count=len(devices),
            )
            return devices
        except Exception as exc:
            log_event(
                logger,
                operation="enumerate",
                status="FAIL",
                sdk_version=version,
                exception=exc,
            )
            raise

    @classmethod
    def open_first(
        cls,
        sdk: DwfLibrary | None = None,
        *,
        logger: logging.Logger | None = None,
        model_contains: str = "Analog Discovery 2",
    ) -> Self:
        sdk = sdk or load_dwf()
        devices = cls.enumerate(sdk, logger=logger)
        if not devices:
            raise NoConnectedDeviceError("No compatible Digilent devices were found")
        match = next(
            (item for item in devices if model_contains.lower() in item.model.lower()),
            None,
        )
        if match is None:
            raise NoConnectedDeviceError(
                f"No device matching {model_contains!r} was found among "
                f"{len(devices)} compatible device(s)"
            )
        return cls(sdk, match, logger=logger).open()

    def query_opened_state(self) -> bool:
        is_opened = ctypes.c_int()
        if not self._sdk.dll.FDwfEnumDeviceIsOpened(
            ctypes.c_int(self.info.index), ctypes.byref(is_opened)
        ):
            raise SDKCallError("FDwfEnumDeviceIsOpened", self._sdk.last_error())
        return bool(is_opened.value)

    def open(self) -> Self:
        if self.is_open:
            return self
        try:
            # Resolve metadata used by logging before acquiring a device handle.
            version = self.sdk_version
            if self.query_opened_state():
                raise DeviceAlreadyInUseError(
                    f"{self.model} ({self.serial}) is already open; "
                    "close WaveForms or the other SDK client"
                )
            handle = ctypes.c_int(INVALID_HANDLE)
            success = self._sdk.dll.FDwfDeviceOpen(
                ctypes.c_int(self.info.index), ctypes.byref(handle)
            )
            if not success or handle.value == INVALID_HANDLE:
                detail = self._sdk.last_error()
                if handle.value != INVALID_HANDLE:
                    self._sdk.dll.FDwfDeviceClose(handle)
                if self.query_opened_state():
                    raise DeviceAlreadyInUseError(
                        f"{self.model} ({self.serial}) became busy while opening"
                    )
                raise SDKCallError("FDwfDeviceOpen", detail)
            self._handle = handle
            log_event(
                self._logger,
                operation="open",
                status="PASS",
                sdk_version=version,
                model=self.model,
                serial=self.serial,
            )
            return self
        except Exception as exc:
            if self.is_open:
                try:
                    self.close()
                except Exception:
                    pass
            log_event(
                self._logger,
                operation="open",
                status="FAIL",
                sdk_version=self._sdk_version,
                model=self.model,
                serial=self.serial,
                exception=exc,
            )
            raise

    def close(self) -> None:
        if not self.is_open:
            return
        handle = self._handle
        self._handle = ctypes.c_int(INVALID_HANDLE)
        try:
            if not self._sdk.dll.FDwfDeviceClose(handle):
                raise SDKCallError("FDwfDeviceClose", self._sdk.last_error())
            log_event(
                self._logger,
                operation="close",
                status="PASS",
                sdk_version=self._sdk_version,
                model=self.model,
                serial=self.serial,
            )
        except Exception as exc:
            log_event(
                self._logger,
                operation="close",
                status="FAIL",
                sdk_version=self._sdk_version,
                model=self.model,
                serial=self.serial,
                exception=exc,
            )
            raise

    def __enter__(self) -> Self:
        return self.open()

    def __exit__(self, exc_type: object, exc: BaseException | None, traceback: object) -> bool:
        try:
            self.close()
        except Exception:
            if exc is None:
                raise
            # Preserve the body exception; the close failure was logged.
        return False
