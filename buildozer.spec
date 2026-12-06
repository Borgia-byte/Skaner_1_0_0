[app]
title = BLE Scanner
package.name = blescanner
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0

# python3.11 должен быть ПЕРВЫМ в списке
requirements = python3,kivy==2.3.1,bleak==0.21.1,plyer,android,cython==3.0.11,setuptools,wheel,charset-normalizer==3.4.2

android.permissions = BLUETOOTH, BLUETOOTH_ADMIN, BLUETOOTH_SCAN, BLUETOOTH_CONNECT, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION

android.api = 34
android.minapi = 24
android.ndk_api = 24

android.build_tools_version = 34.0.0
android.ndk = 25b

android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True

log_level = 2

[buildozer]
log_level = 2
warn_on_root = 1

# ЭТА СТРОКА КРИТИЧЕСКИ ВАЖНА. Она должна быть здесь, без пробелов в начале.
p4a.branch = release-2024.01.17
