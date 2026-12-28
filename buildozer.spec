[app]
title = Wared Zizo App
package.name = waredzizoapp
package.domain = org.zizo
source.dir = .
source.include_exts = py,png,jpg,kv,json,xlsx
version = 0.2
requirements = python3.11,kivy,openpyxl
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 21
android.build_tools = 33.0.0
android.arch = armeabi-v7a,arm64-v8a
android.ndk = 25b
android.python_version = 3.11
android.accept_sdk_license = True
android.allow_backup = True
log_level = 2

[buildozer]
log_level = 2
warn_on_root = 1
