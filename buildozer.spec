[app]
title = Luxury Car Showroom
package.name = luxurycarshowroom
package.domain = org.lutfistore
source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,json,ttf
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Android
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.permissions = INTERNET

[buildozer]
log_level = 2
warn_on_root = 1
