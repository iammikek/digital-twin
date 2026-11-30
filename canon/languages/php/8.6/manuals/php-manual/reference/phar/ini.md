<!-- Source: PHP Documentation, php/doc-en, reference/phar/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name                                        | Default | Changeable   | Changelog |
|---------------------------------------------|---------|--------------|-----------|
| [phar.readonly](#ini.phar.readonly)         | "1"     | `INI_ALL`    |           |
| [phar.require_hash](#ini.phar.require-hash) | "1"     | `INI_ALL`    |           |
| [phar.cache_list](#ini.phar.cache-list)     | ""      | `INI_SYSTEM` |           |

Filesystem and Streams Configuration Options

`phar.readonly` `bool`  
This option disables creation or modification of Phar archives using the `phar` stream or `Phar` object's write support. This setting should always be enabled on production machines, as the phar extension's convenient write support could allow straightforward creation of a php-based virus when coupled with other common security vulnerabilities.

> [!NOTE]
> This setting can only be unset in php.ini due to security reasons. If `phar.readonly` is disabled in php.ini, the user may enable `phar.readonly` in a script or disable it later. If `phar.readonly` is enabled in php.ini, a script may harmlessly "re-enable" the INI variable, but may not disable it.

`phar.require_hash` `bool`  
This option will force all opened Phar archives to contain some kind of signature (currently MD5, SHA1, SHA256, SHA512 and OpenSSL are supported), and will refuse to process any Phar archive that does not contain a signature.

> [!NOTE]
> This setting can only be unset in php.ini. If `phar.require_hash` is disabled in php.ini, the user may enable `phar.require_hash` in a script or disable it later. If `phar.require_hash` is enabled in php.ini, a script may harmlessly "re-enable" the INI variable, but may not disable it.
>
> This setting does not affect reading plain tar files with the `PharData` class.

> [!CAUTION]
> `phar.require_hash` does not provide any security per se, it is merely a measure against running accidentally corrupted Phar archives, because anyone who would be able to tamper with the Phar could easily fix the signature afterwards.

`phar.cache_list` `string`  
Allows mapping phar archives to be pre-parsed at web server startup, providing a performance improvement that brings running files out of a phar archive very close to the speed of running those files from a traditional disk-based installation.

<div class="example">

<div class="title">

phar.cache_list usage example

</div>

    in php.ini (windows):
    phar.cache_list =C:\path\to\phar1.phar;C:\path\to\phar2.phar
    in php.ini (unix):
    phar.cache_list =/path/to/phar1.phar:/path/to/phar2.phar

           

</div>
