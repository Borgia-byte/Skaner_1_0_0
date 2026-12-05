[app]
title = BLE Scanner
package.name = blescanner
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0

# КЛЮЧЕВОЕ ИСПРАВЛЕНИЕ:
# 1. python3.11 вместо python3 (избавляет от ошибки cp314)
# 2. Фиксированные стабильные версии kivy и bleak
# 3. Добавлены setuptools и wheel для корректной сборки
requirements = python3.11,kivy==2.3.0,bleak==0.21.1,plyer,android,setuptools,wheel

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
