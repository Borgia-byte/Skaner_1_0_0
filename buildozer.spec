[app]
title = BLE Scanner
package.name = blescanner
package.domain = org.example

# Исходники
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Версия приложения
version = 1.0.0

# Требования (КРИТИЧНО!)
requirements = python3,kivy,bleak,plyer,android

# Разрешения Android (для BLE!)
android.permissions = BLUETOOTH, BLUETOOTH_ADMIN, BLUETOOTH_SCAN, BLUETOOTH_CONNECT, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION

# API уровни (согласованы)
android.api = 34
android.minapi = 21
android.ndk_api = 33

# Версии SDK/NDK (стабильные)
android.sdk = 34
android.ndk = 25b
android.build_tools_version = 34.0.0

# Архитектура
android.archs = arm64-v8a, armeabi-v7a

# Разрешить установку на внешнее хранилище
android.allow_backup = True

# Логирование (2 = подробно)
log_level = 2
