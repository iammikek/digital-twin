<!-- Source: PHP Documentation, php/doc-en, install/unix/pacman.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing from packages on Arch Linux

While PHP can be installed from source, it is also available through packages on Arch Linux and derivatives that use pacman.

The packages can be installed using the `pacman` command.

## Installing packages

First, note that other related packages may be desired, such as `php-apache` for [Apache](#install.unix.apache2), or `php-fpm` for FastCGI setups.

Before installing a package, it is recommended to ensure the system is up to date. Typically, this is done by running the command `pacman -Syu`.

<div id="install.unix.pacman.example" class="example">

<div class="title">

Pacman Install Example with Apache

</div>

```
# pacman -S php php-apache

   
```

</div>

Pacman will automatically install all dependencies for PHP. The web server may need to be restarted in order for the changes to take effect. For example:

<div id="install.unix.pacman.example2" class="example">

<div class="title">

Restarting Apache once PHP is installed

</div>

```
# systemctl restart httpd

   
```

</div>

## Better control of configuration

In the last section, PHP was installed with only core modules. It is very likely that additional modules will be desired, such as [MySQL](#book.mysql), [cURL](#book.curl), [GD](#book.image), etc. These may also be installed via the `pacman` command.

<div id="install.unix.pacman.config.example" class="example">

<div class="title">

Methods for listing additional PHP packages

</div>

```
# pacman -Ss php

   
```

</div>

The list of packages will include a number of packages that includes PHP extensions such as `php-gd`, `php-intl`, `php-sqlite`, and others. When extensions are installed, additional packages will be automatically installed as necessary to satisfy the dependencies of those packages.

<div id="install.unix.pacman.config.example2" class="example">

<div class="title">

Install PHP with GD

</div>

```
# pacman -S php-gd

   
```

</div>

After installing an extension package, the corresponding entry in `/etc/php/php.ini` must be uncommented to enable it. For example, after installing `php-gd`, uncomment the line `extension=gd` in `/etc/php/php.ini`. Restarting the web server (like Apache) is required before these changes take effect.
