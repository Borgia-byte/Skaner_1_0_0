[app]
title = BLE Scanner
package.name = blescanner
package.domain = org.example

# Исходники
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Версии #
version = 1.0.0

# Требования (КРИТИЧНО!)
requirements = python3,kivy,bleak,asyncio,plyer

# Разрешения Android (для BLE!)
android.permissions = BLUETOOTH, BLUETOOTH_ADMIN, BLUETOOTH_SCAN, BLUETOOTH_CONNECT, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION

# API уровни
android.api = 33
android.minapi = 21
android.ndk_api = 33

android.sdk = 34
android.ndk = 25b
android.build_tools_version = 34.0.0

# Архитектура
android.archs = arm64-v8a, armeabi-v7a

# Форсировать установку на внешнее хранилище (опционально)
android.allow_backup = True

# Логирование
log_level = 2
