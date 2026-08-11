from __future__ import annotations

import ctypes
import json
from pathlib import Path
import tempfile
import unittest

from vectoraccel.device import AD2Device
from vectoraccel.dwf_loader import DwfLibrary
from vectoraccel.errors import (
    DeviceAlreadyInUseError,
    NoConnectedDeviceError,
    SDKCallError,
)
from vectoraccel.logging_utils import configure_logging


class FakeFunction:
    def __init__(self, implementation):
        self.implementation = implementation
        self.argtypes = None
        self.restype = None

    def __call__(self, *args):
        return self.implementation(*args)


class FakeDwfDLL:
    def __init__(
        self,
        *,
        devices=None,
        enum_success=True,
        open_success=True,
        close_success=True,
    ):
        self.devices = devices if devices is not None else [
            {
                "model": "Analog Discovery 2",
                "serial": "SN-TEST-001",
                "user_name": "lab-ad2",
                "opened": False,
            }
        ]
        self.enum_success = enum_success
        self.open_success = open_success
        self.close_success = close_success
        self.close_calls = 0
        self.open_calls = 0
        self.last_error = b"simulated SDK error"

        self.FDwfGetVersion = FakeFunction(self._get_version)
        self.FDwfGetLastErrorMsg = FakeFunction(self._get_last_error)
        self.FDwfEnum = FakeFunction(self._enum)
        self.FDwfEnumDeviceIsOpened = FakeFunction(self._is_opened)
        self.FDwfEnumUserName = FakeFunction(self._user_name)
        self.FDwfEnumDeviceName = FakeFunction(self._device_name)
        self.FDwfEnumSN = FakeFunction(self._serial)
        self.FDwfDeviceOpen = FakeFunction(self._open)
        self.FDwfDeviceClose = FakeFunction(self._close)

    @staticmethod
    def _index(value):
        return value.value if isinstance(value, ctypes.c_int) else int(value)

    @staticmethod
    def _put(pointer, value):
        pointer._obj.value = value

    def _get_version(self, buffer):
        buffer.value = b"3.24.2-test"
        return 1

    def _get_last_error(self, buffer):
        buffer.value = self.last_error
        return 1

    def _enum(self, enum_filter, count_pointer):
        if not self.enum_success:
            return 0
        self._put(count_pointer, len(self.devices))
        return 1

    def _is_opened(self, index, opened_pointer):
        self._put(opened_pointer, int(self.devices[self._index(index)]["opened"]))
        return 1

    def _user_name(self, index, buffer):
        buffer.value = self.devices[self._index(index)]["user_name"].encode()
        return 1

    def _device_name(self, index, buffer):
        buffer.value = self.devices[self._index(index)]["model"].encode()
        return 1

    def _serial(self, index, buffer):
        buffer.value = self.devices[self._index(index)]["serial"].encode()
        return 1

    def _open(self, index, handle_pointer):
        self.open_calls += 1
        if not self.open_success:
            return 0
        self._put(handle_pointer, 42)
        self.devices[self._index(index)]["opened"] = True
        return 1

    def _close(self, handle):
        self.close_calls += 1
        self.devices[0]["opened"] = False
        return int(self.close_success)


def make_sdk(**kwargs):
    dll = FakeDwfDLL(**kwargs)
    return DwfLibrary(dll, "fake-dwf"), dll


class DeviceTests(unittest.TestCase):
    def test_enumerates_all_requested_metadata(self):
        sdk, _ = make_sdk()
        devices = AD2Device.enumerate(sdk)
        self.assertEqual(len(devices), 1)
        self.assertEqual(devices[0].model, "Analog Discovery 2")
        self.assertEqual(devices[0].serial, "SN-TEST-001")
        self.assertEqual(devices[0].user_name, "lab-ad2")
        self.assertFalse(devices[0].is_opened)

    def test_no_devices_has_specific_error(self):
        sdk, _ = make_sdk(devices=[])
        with self.assertRaises(NoConnectedDeviceError):
            AD2Device.open_first(sdk)

    def test_already_in_use_is_not_opened_again(self):
        devices = [{
            "model": "Analog Discovery 2",
            "serial": "SN-BUSY",
            "user_name": "",
            "opened": True,
        }]
        sdk, dll = make_sdk(devices=devices)
        with self.assertRaises(DeviceAlreadyInUseError):
            AD2Device.open_first(sdk)
        self.assertEqual(dll.open_calls, 0)

    def test_open_failure_includes_sdk_error(self):
        sdk, _ = make_sdk(open_success=False)
        with self.assertRaisesRegex(SDKCallError, "simulated SDK error"):
            AD2Device.open_first(sdk)

    def test_nonzero_handle_on_failed_open_is_closed(self):
        sdk, dll = make_sdk(open_success=False)

        def failed_open_with_handle(index, handle_pointer):
            dll.open_calls += 1
            dll._put(handle_pointer, 99)
            return 0

        dll.FDwfDeviceOpen.implementation = failed_open_with_handle
        with self.assertRaises(SDKCallError):
            AD2Device.open_first(sdk)
        self.assertEqual(dll.close_calls, 1)

    def test_enumeration_failure_includes_sdk_error(self):
        sdk, _ = make_sdk(enum_success=False)
        with self.assertRaisesRegex(SDKCallError, "FDwfEnum"):
            AD2Device.enumerate(sdk)

    def test_context_manager_closes_after_body_exception(self):
        sdk, dll = make_sdk()
        with self.assertRaisesRegex(ValueError, "body failed"):
            with AD2Device.open_first(sdk) as device:
                self.assertTrue(device.is_open)
                raise ValueError("body failed")
        self.assertEqual(dll.close_calls, 1)
        self.assertFalse(dll.devices[0]["opened"])

    def test_body_exception_is_preserved_if_close_also_fails(self):
        sdk, dll = make_sdk(close_success=False)
        with self.assertRaisesRegex(ValueError, "original body error"):
            with AD2Device.open_first(sdk):
                raise ValueError("original body error")
        self.assertEqual(dll.close_calls, 1)

    def test_close_is_idempotent(self):
        sdk, dll = make_sdk()
        device = AD2Device.open_first(sdk)
        device.close()
        device.close()
        self.assertEqual(dll.close_calls, 1)

    def test_close_failure_is_reported_and_handle_invalidated(self):
        sdk, _ = make_sdk(close_success=False)
        device = AD2Device.open_first(sdk)
        with self.assertRaisesRegex(SDKCallError, "FDwfDeviceClose"):
            device.close()
        self.assertFalse(device.is_open)

    def test_non_ad2_device_is_not_opened(self):
        devices = [{
            "model": "Digital Discovery",
            "serial": "SN-OTHER",
            "user_name": "",
            "opened": False,
        }]
        sdk, dll = make_sdk(devices=devices)
        with self.assertRaises(NoConnectedDeviceError):
            AD2Device.open_first(sdk)
        self.assertEqual(dll.open_calls, 0)

    def test_structured_log_contains_required_fields(self):
        sdk, _ = make_sdk()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "operations.jsonl"
            logger = configure_logging(path)
            with AD2Device.open_first(sdk, logger=logger):
                pass
            for handler in logger.handlers:
                handler.flush()
            records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
            for handler in list(logger.handlers):
                handler.close()
                logger.removeHandler(handler)
        self.assertEqual([item["operation"] for item in records], ["enumerate", "open", "close"])
        for record in records:
            self.assertIn("timestamp_utc", record)
            self.assertIn("sdk_version", record)
            self.assertIn("device_model", record)
            self.assertIn("serial", record)
            self.assertIn(record["status"], {"PASS", "FAIL"})

    def test_structured_failure_log_contains_exception_details(self):
        sdk, _ = make_sdk(open_success=False)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "failures.jsonl"
            logger = configure_logging(path)
            with self.assertRaises(SDKCallError):
                AD2Device.open_first(sdk, logger=logger)
            for handler in list(logger.handlers):
                handler.flush()
                handler.close()
                logger.removeHandler(handler)
            records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        failure = records[-1]
        self.assertEqual(failure["operation"], "open")
        self.assertEqual(failure["status"], "FAIL")
        self.assertEqual(failure["exception"]["type"], "SDKCallError")
        self.assertIn("simulated SDK error", failure["exception"]["message"])


if __name__ == "__main__":
    unittest.main()
