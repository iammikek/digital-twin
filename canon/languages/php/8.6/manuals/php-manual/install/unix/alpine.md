<!-- Source: PHP Documentation, php/doc-en, install/unix/alpine.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing from packages on Alpine Linux

While PHP can be installed from source, it is also available through packages on Alpine Linux and derivatives that use the `apk` package manager.

The packages can be installed using the `apk` package manager.

## Installing packages

PHP packages in Alpine Linux include the major version number in their name (e.g. `php83` for PHP 8.3). In the examples below, replace `83` with the PHP version available on your Alpine Linux release.

Before installing a package, ensure the package index is up to date by running `apk update`.

<div id="install.unix.alpine.example" class="example">

<div class="title">

Alpine Install Example

</div>

```
# apk add php83

   
```

</div>

Alpine does not configure PHP for a web server automatically. For FastCGI setups, install `php83-fpm` and enable the `php-fpm83` OpenRC service (note that the package name and the service name use different ordering of the version suffix). For example:

<div id="install.unix.alpine.example2" class="example">

<div class="title">

Enabling and starting PHP-FPM

</div>

```
# apk add php83-fpm
# rc-update add php-fpm83 default
# rc-service php-fpm83 start

   
```

</div>

## Better control of configuration

Only the core extensions are installed with the base package. Additional extensions such as [MySQL](#book.mysql), [cURL](#book.curl), [GD](#book.image), etc. can be installed as separate packages.

<div id="install.unix.alpine.config.example" class="example">

<div class="title">

Searching for available PHP packages

</div>

```
# apk search php83

   
```

</div>

The list of packages includes the CLI, FPM, and many extensions. When extensions are installed, their dependencies are automatically resolved.

<div id="install.unix.alpine.config.example2" class="example">

<div class="title">

Install PHP with MySQL, GD

</div>

```
# apk add php83-mysqli php83-gd

   
```

</div>

Extensions are automatically enabled when installed; no manual `php.ini` editing is required. Configuration files are placed in `/etc/php83/conf.d/`. After installing new extensions, PHP-FPM (or the web server) needs to be restarted for the changes to take effect.
