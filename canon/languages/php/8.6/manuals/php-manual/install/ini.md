<!-- Source: PHP Documentation, php/doc-en, install/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

## The configuration file

The primary configuration file (`php.ini`) is read when PHP starts up. For the server module versions of PHP, this happens only once when the web server is started. For the CGI and CLI versions, it happens on every invocation.

PHP locates the primary configuration file as follows:

1.  If the active SAPI provides a specific `php.ini` path override, that is used (for example, the `PHPIniDir` directive in Apache 2, or the `-c` command line option in CGI and CLI).

2.  Otherwise, PHP builds a search path from the following locations:

    - The `PHPRC` environment variable.

    - On Windows, the path configured in the registry (`IniFilePath`).

    - The current working directory, except for SAPIs that disable this, such as CLI.

      > [!NOTE]
      > The Apache web server changes the directory to root at startup, causing PHP to attempt to read `php.ini` from the root filesystem if it exists.

    - The directory of the PHP executable or SAPI module.

    - The directory specified by the `--with-config-file-path` compile time option, or the Windows directory (`C:\windows` or `C:\winnt`) on Windows.

3.  PHP then looks for `php-SAPI.ini` in that search path, and if that is not found, for `php.ini`. The SAPI name can be determined with `php_sapi_name`.

After the primary configuration file step, PHP may additionally scan for `.ini` files in the path specified by the `PHP_INI_SCAN_DIR` environment variable, or, if that is not set, by the `--with-config-file-scan-dir` compile time option.

### Windows registry location

On Windows, PHP may obtain the location of the primary configuration file from the registry using the `IniFilePath` value.

The exact registry keys examined depend on the PHP version and whether PHP and Windows are 32-bit or 64-bit.

For 32-bit PHP on a 32-bit OS, or 64-bit PHP on a 64-bit OS, the following registry keys are examined in order:

- `[HKEY_LOCAL_MACHINE\SOFTWARE\PHP\x.y.z]`

- `[HKEY_LOCAL_MACHINE\SOFTWARE\PHP\x.y]`

- `[HKEY_LOCAL_MACHINE\SOFTWARE\PHP\x]`

- `[HKEY_LOCAL_MACHINE\SOFTWARE\PHP]`

In these keys, `x`, `y`, and `z` refer to the PHP major, minor, and release versions. If any of these keys contains an `IniFilePath` value, the first one found is used.

For 32-bit PHP on a 64-bit OS, the following registry keys are examined in order:

- `[HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\PHP\x.y.z]`

- `[HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\PHP\x.y]`

- `[HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\PHP\x]`

- `[HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\PHP]`

If any of these keys contains an `IniFilePath` value, the first one found is used.

### Configuration file syntax

Environment variables can be referenced within configuration values in `php.ini` as shown below. As of PHP 8.3.0, a fallback value can be specified that will be used when the referenced variable is not defined.

<div class="example">

<div class="title">

`php.ini` Environment Variables

</div>

```
; PHP_MEMORY_LIMIT is taken from environment
memory_limit = ${PHP_MEMORY_LIMIT}
; If PHP_MAX_EXECUTION_TIME is not defined, it will fall back to 30
max_execution_time = ${PHP_MAX_EXECUTION_TIME:-30}

    
```

</div>

The `php.ini` directives handled by extensions are documented on the respective pages of the extensions themselves. A [list of the core directives](#ini) is available in the appendix. Not all PHP directives are necessarily documented in this manual: for a complete list of directives available in your PHP version, please read your well commented `php.ini` file. Alternatively, you may find [the latest `php.ini`](https://github.com/php/php-src/blob/master/php.ini-production) from Git helpful too.

<div class="example">

<div class="title">

`php.ini` example

</div>

```
; any text on a line after an unquoted semicolon (;) is ignored
[php] ; section markers (text within square brackets) are also ignored
; Boolean values can be set to either:
;    true, on, yes
; or false, off, no, none
register_globals = off
track_errors = yes

; you can enclose strings in double-quotes
include_path = ".:/usr/local/lib/php"

; backslashes are treated the same as any other character
include_path = ".;c:\php\lib"

    
```

</div>

It is possible to refer to existing .ini variables from within .ini files. Example: `open_basedir = ${open_basedir} ":/new/dir"`.

### Scan directories

It is possible to configure PHP to scan for .ini files in a directory after reading `php.ini`. This can be done at compile time by setting the `--with-config-file-scan-dir` option. The scan directory can then be overridden at run time by setting the `PHP_INI_SCAN_DIR` environment variable.

It is possible to scan multiple directories by separating them with the platform-specific path separator (`;` on Windows, NetWare and RISC OS; `:` on all other platforms; the value PHP is using is available as the `PATH_SEPARATOR` constant). If a blank directory is given in `PHP_INI_SCAN_DIR`, PHP will also scan the directory given at compile time via `--with-config-file-scan-dir`.

Within each directory, PHP will scan all files ending in `.ini` in alphabetical order. A list of the files that were loaded, and in what order, is available by calling `php_ini_scanned_files`, or by running PHP with the `--ini` option.

<div class="informalexample">

    Assuming PHP is configured with --with-config-file-scan-dir=/etc/php.d,
    and that the path separator is :...

    $ php
      PHP will load all files in /etc/php.d/*.ini as configuration files.

    $ PHP_INI_SCAN_DIR=/usr/local/etc/php.d php
      PHP will load all files in /usr/local/etc/php.d/*.ini as
      configuration files.

    $ PHP_INI_SCAN_DIR=:/usr/local/etc/php.d php
      PHP will load all files in /etc/php.d/*.ini, then
      /usr/local/etc/php.d/*.ini as configuration files.

    $ PHP_INI_SCAN_DIR=/usr/local/etc/php.d: php
      PHP will load all files in /usr/local/etc/php.d/*.ini, then
      /etc/php.d/*.ini as configuration files.

        

</div>

## .user.ini files

PHP includes support for configuration INI files on a per-directory basis. These files are processed *only* by the CGI/FastCGI SAPI. This functionality obsoletes the PECL htscanner extension. If you are running PHP as Apache module, use `.htaccess` files for the same effect.

In addition to the main `php.ini` file, PHP scans for INI files in each directory, starting with the directory of the requested PHP file, and working its way up to the current document root (as set in `$_SERVER['DOCUMENT_ROOT']`). In case the PHP file is outside the document root, only its directory is scanned.

Only INI settings with the modes `INI_ALL`, `INI_PERDIR` and `INI_USER` will be recognized in .user.ini-style INI files.

Two new INI directives, [user_ini.filename](#ini.user-ini.filename) and [user_ini.cache_ttl](#ini.user-ini.cache-ttl) control the use of user INI files.

[user_ini.filename](#ini.user-ini.filename) sets the name of the file PHP looks for in each directory; if set to an empty string, PHP doesn't scan at all. The default is `.user.ini`.

[user_ini.cache_ttl](#ini.user-ini.cache-ttl) controls how often user INI files are re-read. The default is 300 seconds (5 minutes).

## Where a configuration setting may be set

These modes determine when and where a PHP directive may or may not be set, and each directive within the manual refers to one of these modes. For example, some settings may be set within a PHP script using `ini_set`, whereas others may require `php.ini` or `httpd.conf`.

For example, the [output_buffering](#ini.output-buffering) setting is `INI_PERDIR` therefore it may not be set using `ini_set`. However, the [display_errors](#ini.display-errors) directive is `INI_ALL` therefore it may be set anywhere, including with `ini_set`.

`INI_USER` (`int`)  
Entry can be set in user scripts (like with `ini_set`) or in the [Windows registry](#configuration.changes.windows). Entry can be set in `.user.ini`

`INI_PERDIR` (`int`)  
Entry can be set in `php.ini`, `.htaccess`, `httpd.conf` or `.user.ini`

`INI_SYSTEM` (`int`)  
Entry can be set in `php.ini` or `httpd.conf`

`INI_ALL` (`int`)  
Entry can be set anywhere

## How to change configuration settings

### Running PHP as an Apache module

When using PHP as an Apache module, you can also change the configuration settings using directives in Apache configuration files (e.g. `httpd.conf`) and `.htaccess` files. You will need "AllowOverride Options" or "AllowOverride All" privileges to do so.

There are several Apache directives that allow you to change the PHP configuration from within the Apache configuration files. For a listing of which directives are `INI_ALL`, `INI_PERDIR`, or `INI_SYSTEM`, have a look at the [List of php.ini directives](#ini.list) appendix.

`php_value` `name` `value`  
Sets the value of the specified directive. Can be used only with `INI_ALL` and `INI_PERDIR` type directives. To clear a previously set value use `none` as the value.

> [!NOTE]
> Don't use `php_value` to set boolean values. `php_flag` (see below) should be used instead.

`php_flag` `name` `on|off`  
Used to set a boolean configuration directive. Can be used only with `INI_ALL` and `INI_PERDIR` type directives.

`php_admin_value` `name` `value`  
Sets the value of the specified directive. This *can not be used* in `.htaccess` files. Any directive type set with `php_admin_value` can not be overridden by `.htaccess` or `ini_set`. To clear a previously set value use `none` as the value.

`php_admin_flag` `name` `on|off`  
Used to set a boolean configuration directive. This *can not be used* in `.htaccess` files. Any directive type set with `php_admin_flag` can not be overridden by `.htaccess` or `ini_set`.

<div class="example">

<div class="title">

Apache configuration example

</div>

```
<IfModule mod_php5.c>
  php_value include_path ".:/usr/local/lib/php"
  php_admin_flag engine on
</IfModule>
<IfModule mod_php4.c>
  php_value include_path ".:/usr/local/lib/php"
  php_admin_flag engine on
</IfModule>

     
```

</div>

> [!CAUTION]
> PHP constants do not exist outside of PHP. For example, in `httpd.conf` you can not use PHP constants such as `E_ALL` or `E_NOTICE` to set the [error_reporting](#ini.error-reporting) directive as they will have no meaning and will evaluate to *0*. Use the associated bitmask values instead. These constants can be used in `php.ini`

### Changing PHP configuration via the Windows registry

When running PHP on Windows, the configuration values can be modified on a per-directory basis using the Windows registry. The configuration values are stored in the registry key `HKLM\SOFTWARE\PHP\Per Directory Values`, in the sub-keys corresponding to the path names. For example, configuration values for the directory `c:\inetpub\wwwroot` would be stored in the key `HKLM\SOFTWARE\PHP\Per Directory Values\c\inetpub\wwwroot`. The settings for the directory would be active for any script running from this directory or any subdirectory of it. The values under the key should have the name of the PHP configuration directive and the string value. PHP constants in the values are not parsed. However, only configuration values changeable in `INI_USER` can be set this way, `INI_PERDIR` values can not, because these configuration values are re-read for each request.

### Other interfaces to PHP

Regardless of how you run PHP, you can change certain values at runtime of your scripts through `ini_set`. See the documentation on the `ini_set` page for more information.

If you are interested in a complete list of configuration settings on your system with their current values, you can execute the `phpinfo` function, and review the resulting page. You can also access the values of individual configuration directives at runtime using `ini_get` or `get_cfg_var`.
