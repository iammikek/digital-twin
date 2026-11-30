<!-- Source: PHP Documentation, php/doc-en, install/unix/dnf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing from packages on GNU/Linux distributions that use DNF

While PHP can be installed from source, it is also available through packages on systems that use DNF, such as Red Hat Enterprise Linux, OpenSUSE, Fedora, CentOS, Rocky Linux, and Oracle Enterprise Linux.

The packages can be installed using the `dnf` command.

## Installing packages

First, note that other related packages may be desired like `php-pear` for [PEAR](https://pear.php.net/), or `php-mysqlnd` for the [MySQL extension](#book.mysqlnd).

Second, before installing a package, it's wise to ensure the package list is up to date. Typically, this is done by running the command `dnf update`.

<div id="install.unix.dnf.example" class="example">

<div class="title">

DNF Install Example

</div>

```
# dnf install php php-common php-fpm

   
```

</div>

DNF will automatically install the configuration for PHP for the web server, but it may need to be restarted in order for the changes to take effect. For example:

<div id="install.unix.dnf.example2" class="example">

<div class="title">

Restarting Apache httpd once PHP is installed

</div>

```
# sudo systemctl restart httpd

   
```

</div>

## Better control of configuration

In the last section, PHP was installed with only core modules. It's very likely that additional modules will be desired, such as [MySQL](#book.mysql), [cURL](#book.curl), [GD](#book.image), etc. These may also be installed via the `dnf` command.

<div id="install.unix.dnf.config.example" class="example">

<div class="title">

Methods for listing additional PHP packages

</div>

```
# dnf search php

   
```

</div>

The list of packages will include a large number of packages that include basic PHP components, such as `php-cli`, `php-fpm`, and `php-devel`, as well as many PHP extensions. When extensions are installed, additional packages will be automatically installed as necessary to satisfy the dependencies of those packages.

<div id="install.unix.dnf.config.example2" class="example">

<div class="title">

Install PHP with MySQL, GD

</div>

```
# dnf install php-mysqlnd php-gd

   
```

</div>

DNF will automatically add the appropriate lines to the different `php.ini` related files like `/etc/php.ini`, `/etc/php.d/*.ini`, etc. and depending on the extension will add entries similar to `extension=foo.so`. However, restarting the web server and PHP-FPM is required before these changes take effect.
