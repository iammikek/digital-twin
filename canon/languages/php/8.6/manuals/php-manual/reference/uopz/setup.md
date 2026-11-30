<!-- Source: PHP Documentation, php/doc-en, reference/uopz/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

As of uopz 5.0 PHP 7.0 is required. As of uopz 5.1, PHP 7.1+ is required.

## Installation

uopz releases are hosted by PECL and the source code by [github](https://github.com/krakjoe/uopz), the easiest route to installation is the normal PECL route: <https://pecl.php.net/package/uopz>.

Windows users can download prebuilt release binaries from the [PECL](https://pecl.php.net/package/uopz) website.

As of uopz 5.0.0 the extension must be loaded as [extension](#ini.extension). Before this version it must be loaded as [zend_extension](#ini.zend-extension).

## Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [uopz.disable](#ini.uopz.disable) | "0" | `INI_SYSTEM` | Available as of uopz 5.0.2 |
| [uopz.exit](#ini.uopz.exit) | "0" | `INI_SYSTEM` | Available as of uopz 6.0.1 |
| [uopz.overloads](#ini.uopz.overloads) | "1" | `INI_SYSTEM` | Available as of uopz 2.0.2. Removed as of uopz 5.0.0. |

uopz Configure Options

`uopz.disable` `bool`  
If enabled, uopz should stop having any effect on the engine.

`uopz.exit` `bool`  
Whether to allow the execution of exit opcodes or not. This setting can be overridden during runtime by calling `uopz_allow_exit`.

`uopz.overloads` `bool`  
Enables the ability to use `uopz_overload`.

> [!NOTE]
> When running with OPcache enabled, it may be necessary to disable all [OPcache optimizations](#ini.opcache.optimization-level) (`opcache.optimization_level=0`).
