[app]
title = Wared Zizo App
package.name = waredzizoapp
package.domain = org.zizo
source.dir = .
source.include_exts = py,png,jpg,kv,json,xlsx
version = 0.2
requirements = python3,kivy,openpyxl
orientation = portrait
fullscreen = 0
android.api = 31
android.build_tools = 31.0.0
p4a.branch = release
android.arch = armeabi-v7a,arm64-v8a
android.ndk = 21e
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
