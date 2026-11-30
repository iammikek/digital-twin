<!-- Source: PHP Documentation, php/doc-en, reference/apcu/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Installation

<https://pecl.php.net/package/apcu>.

> [!TIP]
> PHP 7 has a separate module ([apcu-bc](https://pecl.php.net/apcu_bc)) for backwards compatibility with APC.
>
> In backward compatibility mode, APCu registers the applicable APC functions with backward compatible prototypes.
>
> Where an APC function accepted `cache_type`, it is simply ignored by the backward compatible version, and omitted from the prototype for the APCu version.

> [!WARNING]
> As of PHP 8.0.0, apcu-bc is no longer supported.

> [!NOTE]
> On Windows, APCu needs a temp path to exist, and be writable by the web server. It checks the TMP, TEMP and USERPROFILE environment variables in that order and finally tries the WINDOWS directory if none of those are set.

> [!NOTE]
> For more in-depth, highly technical implementation details, see the [ developer-supplied TECHNOTES file ](https://github.com/php/pecl-caching-apc/blob/master/TECHNOTES.txt).

APCu sources can be found [here](https://github.com/krakjoe/apcu).
