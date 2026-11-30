<!-- Source: PHP Documentation, php/doc-en, install/windows/iis.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation with IIS for Windows

## Installing IIS

Internet Information Services (IIS) is built in to Windows. On Windows Server, the IIS role can be added via the Server Manager. The CGI Role Feature needs to be included. On Windows Desktop, IIS has to be added via the Control Panel's Add/Remove Programs. The Microsoft documentation has [detailed instructions for enabling IIS](https://docs.microsoft.com/en-us/previous-versions/ms181052(v=vs.80)). For development, [IIS/Express](https://www.microsoft.com/en-us/download/details.aspx?id=48264) can also be used.

> [!NOTE]
> The Non-Thread Safe (NTS) version of PHP should be installed when using the FastCGI handler with IIS.

## Configuring PHP with IIS

In IIS Manager, Install FastCGI module and add a handler mapping for `.php` to the path to `php-cgi.exe` (not `php.exe`)

The `APPCMD` command line tool can be used to script IIS configuration.

## Example batch script

<div class="example">

<div class="title">

Command line to configure IIS and PHP

</div>

    @echo off

    REM download .ZIP file of PHP build from https://www.php.net/downloads.php?os=windows

    REM path to directory into which PHP .ZIP file was decompressed (no trailing \)
    set phppath=c:\php


    REM Clear current PHP handlers
    %windir%\system32\inetsrv\appcmd clear config /section:system.webServer/fastCGI
    REM The following command will generate an error message if PHP is not installed. This can be ignored.
    %windir%\system32\inetsrv\appcmd set config /section:system.webServer/handlers /-[name='PHP_via_FastCGI']

    REM Set up the PHP handler
    %windir%\system32\inetsrv\appcmd set config /section:system.webServer/fastCGI /+[fullPath='%phppath%\php-cgi.exe']
    %windir%\system32\inetsrv\appcmd set config /section:system.webServer/handlers /+[name='PHP_via_FastCGI',path='*.php',verb='*',modules='FastCgiModule',scriptProcessor='%phppath%\php-cgi.exe',resourceType='Unspecified']
    %windir%\system32\inetsrv\appcmd set config /section:system.webServer/handlers /accessPolicy:Read,Script

    REM Configure FastCGI Variables
    %windir%\system32\inetsrv\appcmd set config -section:system.webServer/fastCgi /[fullPath='%phppath%\php-cgi.exe'].instanceMaxRequests:10000
    %windir%\system32\inetsrv\appcmd.exe set config -section:system.webServer/fastCgi /+"[fullPath='%phppath%\php-cgi.exe'].environmentVariables.[name='PHP_FCGI_MAX_REQUESTS',value='10000']"
    %windir%\system32\inetsrv\appcmd.exe set config -section:system.webServer/fastCgi /+"[fullPath='%phppath%\php-cgi.exe'].environmentVariables.[name='PHPRC',value='%phppath%\php.ini']"

       

</div>
