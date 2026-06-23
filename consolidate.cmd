@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\consolidate-to-parent-repo.ps1" %*
