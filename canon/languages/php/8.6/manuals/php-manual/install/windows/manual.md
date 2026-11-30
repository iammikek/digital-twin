<!-- Source: PHP Documentation, php/doc-en, install/windows/manual.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Manual installation of pre-built binaries

## Installation requirements

PHP is only available for 32-bit x86 or 64-bit x64 systems, and does not currently run on Windows RT or Windows on ARM. As of version 8.3.0, PHP requires Windows 8 or Windows Server 2012. Versions after 7.2.0 required Windows 2008 R2 or Windows 7. Versions before 7.2.0 supported Windows 2008 and Vista.

PHP requires the Visual C runtime (CRT). Official PHP builds use Visual Studio and require a compatible [Microsoft Visual C++ v14 Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist/).

The x86 CRT must be downloaded for use with PHP x86 builds and the x64 CRT for PHP x64 builds. If CRT is already installed, the installer will display a message that it was already installed and not make any changes. The CRT installer supports the `/quiet` and `/norestart` command-line switches, so the installation can be scripted.

## Where to download PHP binaries

Windows builds are available on the [Windows downloads page](https://www.php.net/downloads.php?os=windows). All builds are optimized (PGO), and QA and GA releases are thoroughly tested.

## Pre-built PECL Extensions

Pre-built Windows versions of PECL extensions are distributed as DLL files on the extension's PECL page.

Binaries are not available for extensions that use features specific to other systems, like Unix, or depend on libraries that are not available on Windows.

## Build types

There are four types of PHP builds:

- Thread-Safe (TS) - for single process web servers, like Apache with mod_php
- Non-Thread-Safe (NTS) - for IIS and other FastCGI web servers (Apache with mod_fastcgi) and recommended for command-line scripts
- x86 - for 32-bit systems.
- x64 - for 64-bit systems.
