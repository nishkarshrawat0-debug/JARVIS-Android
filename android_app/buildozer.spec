[app]
title = JARVIS AI
package.name = jarvisai
package.domain = org.nishkarsh
source.dir = .
source.include_exts = py,json
source.include_patterns = *.py,*.json
version = 1.0
requirements = python3,kivy,pyjnius,android
p4a.branch = develop
orientation = portrait
fullscreen = 0

android.permissions = RECORD_AUDIO,INTERNET
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
