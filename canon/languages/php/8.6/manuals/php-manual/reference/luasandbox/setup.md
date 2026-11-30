<!-- Source: PHP Documentation, php/doc-en, reference/luasandbox/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

To use this extension, Lua 5.1 will need to be installed, available on the [Lua homepage](https://www.lua.org/).

To make full use of the timer features, LuaSandbox should be installed on Linux.

If FreeBSD or Mac OS X is used, only real (wall-clock) time is supported, the functions purporting to return CPU time will actually return wall clock time.

If Windows is used, no timer functions will be supported. The time limits will be inoperable.

## Installation

If the operating system is Debian 10 or later, or Ubuntu 18.04 or later, then LuaSandbox should typically be installed from the package `php-luasandbox`:

```
sudo apt-get install php-luasandbox

   
```

To install LuaSandbox using [PIE](https://github.com/php/pie), run the following command:

```
pie install wikimedia/luasandbox

   
```

> [!NOTE]
> Old releases can be found in the [LuaSandbox PECL package](https://pecl.php.net/package/luasandbox).
