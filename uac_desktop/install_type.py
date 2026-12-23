"""Distribution identity shared by the packager, app and updater."""
from __future__ import annotations

import ctypes
import json
import struct
import sys
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from . import __version__

APP_EXE = "Oryx-SNI-Spoofer.exe"
UPDATER_EXE = "Oryx-SNI-Spoofer-Update.exe"
PORTABLE_MARKER = "oryx-package.json"
UPGRADE_CODE = "{C4A7E219-8F3D-4B61-9E2C-7D1F5A8B3330}"
APP_COMPONENT = "{7E91D54B-3C28-4F90-A6B4-91C8E2F03331}"
PORTABLE_ASSET = "Oryx-SNI-Spoofer-Windows-Portable.zip"
MSI_ASSET = "Oryx-SNI-Spoofer-Windows-Setup.msi"
REQUIRED_RUNTIME = (
    "_internal/bin/xray.exe", "_internal/bin/geoip.dat", "_internal/bin/geosite.dat",
    "_internal/bin/sing-box.exe", "_internal/bin/libcronet.dll", "_internal/bin/aether.exe",
    "_internal/bin/keyfetch-net.ps1", "_internal/bin/uac-psiphon.exe", "_internal/bin/uac-pow-guard.exe",
    "_internal/bin/uac-direct.exe", "_internal/bin/uac-direct-xray.exe",
    "_internal/bin/uac-direct-mask.exe", "_internal/bin/uac-direct-guard.exe",
    "_internal/assets/pow_server_entries.txt",
)


class InstallType(str, Enum):
    DEVELOPMENT = "development"
    PORTABLE = "portable"
    MSI = "msi"


@dataclass(frozen=True)
class Installation:
    kind: InstallType
    executable: Path
    version: str
    architecture: str = ""


def pe_architecture(path: Path) -> str:
    with path.open("rb") as stream:
        header = stream.read(64)
        if len(header) < 64 or header[:2] != b"MZ":
            raise ValueError(f"Invalid Windows executable: {path.name}")
        stream.seek(struct.unpack_from("<I", header, 60)[0])
        signature = stream.read(6)
        if not signature.startswith(b"PE\0\0") or len(signature) != 6:
            raise ValueError(f"Invalid PE header: {path.name}")
        return {b"\x64\x86": "x64", b"\x4c\x01": "x86", b"\x64\xaa": "arm64"}.get(signature[4:], "")


def portable_metadata(version: str, architecture: str) -> dict:
    return {"schema": 1, "product": "Oryx-SNI-Spoofer", "kind": "portable",
            "version": version, "architecture": architecture}


def _msi_property(msi, product: str, name: str) -> str:
    output = ctypes.create_unicode_buffer(512)
    size = ctypes.c_uint(len(output))
    if msi.MsiGetProductInfoW(product, name, output, ctypes.byref(size)) != 0:
        raise OSError(f"Could not read Windows Installer property {name}")
    return output.value


def registered_msi_product(executable: Path) -> tuple[str, str] | None:
    """Return the product code and version that own this exact executable."""
    msi = ctypes.WinDLL("msi.dll")
    for index in range(256):
        product = ctypes.create_unicode_buffer(39)
        status = msi.MsiEnumRelatedProductsW(UPGRADE_CODE, 0, index, product)
        if status == 259:  # ERROR_NO_MORE_ITEMS
            return None
        if status != 0:
            raise OSError(f"Could not query Windows Installer ({status})")
        path = ctypes.create_unicode_buffer(32768)
        size = ctypes.c_uint(len(path))
        state = msi.MsiGetComponentPathW(product.value, APP_COMPONENT, path, ctypes.byref(size))
        if state == 3 and Path(path.value).resolve() == executable.resolve():  # INSTALLSTATE_LOCAL
            return product.value, _msi_property(msi, product.value, "VersionString")
    raise OSError("Too many related Windows Installer products")


def registered_msi(executable: Path) -> str | None:
    product = registered_msi_product(executable)
    return product[1] if product else None


def detect_distribution(executable: Path, version: str) -> Installation:
    executable = executable.resolve()
    development = Installation(InstallType.DEVELOPMENT, executable, version)
    try:
        architecture = pe_architecture(executable)
        if not architecture:
            return development
        registered = registered_msi(executable)
        if registered is not None:
            if registered == version:
                return Installation(InstallType.MSI, executable, version, architecture)
            return development
        marker_path = executable.parent / PORTABLE_MARKER
        with marker_path.open("rb") as stream:
            marker = json.loads(stream.read(4096))
        if marker == portable_metadata(version, architecture) and (executable.parent / "_internal").is_dir():
            return Installation(InstallType.PORTABLE, executable, version, architecture)
    except (OSError, ValueError):
        pass
    return development


def current_installation() -> Installation:
    executable = Path(sys.executable)
    if sys.platform != "win32" or not getattr(sys, "frozen", False):
        return Installation(InstallType.DEVELOPMENT, executable, __version__)
    return detect_distribution(executable, __version__)
