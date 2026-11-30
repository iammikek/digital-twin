<!-- Source: PHP Documentation, php/doc-en, install/windows/apache2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation for Apache 2.x on Windows systems

This section contains notes and hints specific to Apache 2.x installs of PHP on Microsoft Windows systems.

> [!NOTE]
> Please read the [manual installation steps](#install.windows.manual) first!

It is strongly recommended to consult the [Apache Documentation](https://httpd.apache.org/docs/current/) to get a basic understanding of the Apache 2.x Server. Also consider reading the [Windows specific notes](https://httpd.apache.org/docs/current/platform/windows.html) for Apache 2.x before reading on here.

Download the most recent version of [Apache 2.x](https://www.apachelounge.com/download/) and a fitting PHP version. Follow the [Manual Installation Steps](#install.windows.manual) and come back to go on with the integration of PHP and Apache.

There are three ways to set up PHP to work with Apache 2.x on Windows. PHP can be run as a handler, as a CGI, or under FastCGI.

## Installing as an Apache handler

> [!NOTE]
> When using the apache2handler SAPI, the Thread Safe (TS) version of PHP must be used.

To load the PHP module for Apache 2.x, the following lines in the Apache `httpd.conf` configuration file must be inserted:

<div class="example">

<div class="title">

PHP and Apache 2.x as handler

</div>

```
# before PHP 8.0.0 the name of the module was php7_module
LoadModule php_module "c:/php/php8apache2_4.dll"
<FilesMatch \.php$>
    SetHandler application/x-httpd-php
</FilesMatch>
# configure the path to php.ini
PHPIniDir "C:/php"

    
```

</div>

> [!NOTE]
> The actual path to PHP must be substituted instead of `C:/php/` in the above examples. Make sure that the file referenced in the `LoadModule` directive is at the specified location. Use `php7apache2_4.dll` for PHP 7, or `php8apache2_4.dll` for PHP 8.

## Running PHP as CGI

It is strongly recommended to consult the [Apache CGI documentation](https://httpd.apache.org/docs/current/howto/cgi.html) for a more complete understanding of running CGI on Apache.

To run PHP as CGI, the php-cgi files will need to be placed in a directory designated as a CGI directory using the ScriptAlias directive.

A `#!` line will need to be placed in the PHP files, which point to the location of the PHP binary:

<div class="example">

<div class="title">

PHP and Apache 2.x as CGI

</div>

    #!C:/php/php.exe
    <?php
      phpinfo();
    ?>

        

</div>

## Running PHP under FastCGI

Running PHP under FastCGI has a number of advantages over running it as a CGI. Setting it up this way is fairly straightforward:

Obtain `mod_fcgid` from [https://www.apachelounge.com](https://www.apachelounge.com/download/). Win32 binaries are available for download from that site. Install the module according to the instructions that will come with it.

Configure the web server as shown below, taking care to adjust any paths to reflect how it is installed on the system:

<div class="example">

<div class="title">

Configure Apache to run PHP as FastCGI

</div>

    LoadModule fcgid_module modules/mod_fcgid.so
    # Where is the php.ini file?
    FcgidInitialEnv PHPRC        "c:/php"
    <FilesMatch \.php$>
        SetHandler fcgid-script
    </FilesMatch>
    FcgidWrapper "c:/php/php-cgi.exe" .php

        

</div>

Files with a `.php` extension will now be executed by the PHP FastCGI wrapper.
