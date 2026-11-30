<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/phpinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

phpinfo

Outputs information about PHP's configuration

# Description

    true phpinfo([int $flags = INFO_ALL])

Outputs a large amount of information about the current state of PHP. This includes information about PHP compilation options and extensions, the PHP version, server information and environment (if compiled as a module), the PHP environment, OS version information, paths, master and local values of configuration options, HTTP headers, and the PHP License.

Because every system is setup differently, `phpinfo` is commonly used to check [configuration settings](#configuration) and for available [predefined variables](#language.variables.predefined) on a given system.

`phpinfo` is also a valuable debugging tool as it contains all EGPCS (Environment, GET, POST, Cookie, Server) data.

# Parameters

`flags`  
The output may be customized by passing one or more of the following *constants* bitwise values summed together in the optional `flags` parameter. One can also combine the respective constants or bitwise values together with the [bitwise or operator](#language.operators.bitwise).

| Name (constant) | Value | Description |
|----|----|----|
| INFO_GENERAL | 1 | The configuration line, `php.ini` location, build date, Web Server, System and more. |
| INFO_CREDITS | 2 | PHP Credits. See also `phpcredits`. |
| INFO_CONFIGURATION | 4 | Current Local and Master values for PHP directives. See also `ini_get`. |
| INFO_MODULES | 8 | Loaded modules and their respective settings. See also `get_loaded_extensions`. |
| INFO_ENVIRONMENT | 16 | Environment Variable information that's also available in `$_ENV`. |
| INFO_VARIABLES | 32 | Shows all [ predefined variables](#language.variables.predefined) from EGPCS (Environment, GET, POST, Cookie, Server). |
| INFO_LICENSE | 64 | PHP License information. See also the [license FAQ](https://www.php.net/license/). |
| INFO_ALL | -1 | Shows all of the above. |

`phpinfo` options

# Return Values

# Examples

<div class="example">

<div class="title">

`phpinfo` Example

</div>

```
<?php

// Show all information, defaults to INFO_ALL
phpinfo();

// Show just the module information.
// phpinfo(8) yields identical results.
phpinfo(INFO_MODULES);

?>

    
```

</div>

# Notes

> [!NOTE]
> In versions of PHP before 5.5, parts of the information displayed are disabled when the [expose_php](#ini.expose-php) configuration setting is set to `off`. This includes the PHP and Zend logos, and the credits.

> [!NOTE]
> `phpinfo` outputs plain text instead of HTML when using the CLI mode.

# See Also

`phpversion`, `phpcredits`, `ini_get`, `ini_set`, `get_loaded_extensions`, [Predefined Variables](#language.variables.predefined)
