<!-- Source: PHP Documentation, php/doc-en, appendices/ini.sections.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# List of `php.ini` sections

This list includes the `php.ini` sections you can set to configure your PHP setup on a per Host or Path basis. These sections are optional.

These sections don't directly affect PHP. They are used to group other `php.ini` directives together and to get them to act upon a particular host or on a particular path.

These sections are used only in CGI/FastCGI mode and they can not set [extension](#ini.extension) and [zend_extension](#ini.zend-extension) directives.

Directives set in these sections cannot be overridden by [.user.ini](#configuration.file.per-user) files or at runtime, like those set with [php_admin_value](#configuration.changes.apache).

Regardless of their order in `php.ini`, [\[PATH=\]](#ini.per-path) takes precedence over [\[HOST=\]](#ini.per-host), and a deeper path over a shallower one. With [PHP-FPM](#install.fpm), these sections also take precedence over the pool configuration and FastCGI parameters, including `php_admin_value` and `PHP_ADMIN_VALUE`.

| Name                       | Changeable   | Changelog |
|----------------------------|--------------|-----------|
| [\[HOST=\]](#ini.per-host) | `INI_SYSTEM` |           |
| [\[PATH=\]](#ini.per-path) | `INI_SYSTEM` |           |

Sections

`[HOST=<host>]`  
This section allows you to define a set of `php.ini` directives that will take effect on the named host.

<div class="example">

<div class="title">

Activate full on-screen error reporting for dev. domain

</div>

```
[HOST=dev.site.com]
error_reporting = E_ALL
display_errors = On

        
```

</div>

`[PATH=<path>]`  
This section allows you to define a set of `php.ini` directives that will take effect when a script runs from the named path.

<div class="example">

<div class="title">

Add security script for protected areas

</div>

```
[PATH=/home/site/public/secure]
auto_prepend_file=security.php

        
```

</div>
