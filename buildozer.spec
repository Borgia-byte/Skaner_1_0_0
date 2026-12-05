[app]
title = BLE Scanner
package.name = blescanner
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0

requirements = python3,kivy,bleak,plyer,android

android.permissions = BLUETOOTH, BLUETOOTH_ADMIN, BLUETOOTH_SCAN, BLUETOOTH_CONNECT, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION

android.api = 34
android.minapi = 24
android.ndk_api = 24

# ЖЕСТКО ЗАДАЕМ ВЕРСИЮ (кавычки обязательны для надежности)
android.build_tools_version = "34.0.0"
android.ndk = "25b"

android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True

log_level = 2

[buildozer]
log_level = 2
warn_on_root = 1
