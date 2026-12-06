[app]
title = BLE Scanner
package.name = blescanner
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0

# КЛЮЧЕВОЕ ИСПРАВЛЕНИЕ:
# 1. python3 (официальное имя рецепта, сборщик возьмет стабильную 3.10/3.11)
# 2. kivy==2.2.1 (самая стабильная версия для Android)
# 3. cython==0.29.33 (ОБЯЗАТЕЛЬНО здесь, чтобы перебить Cython 3.x)
requirements = python3,kivy==2.2.1,bleak==0.21.1,plyer,android,cython==0.29.33,setuptools,wheel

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
