<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/phpversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

phpversion

Gets the current PHP version

# Description

    string phpversion([string $extension = null])

Returns a string containing the version of the currently running PHP parser or extension.

# Parameters

`extension`  
An optional extension name.

# Return Values

Returns the current PHP version as a `string`. If a `string` argument is provided for `extension` parameter, `phpversion` returns the version of that extension, or `false` if there is no version information associated or the extension isn't enabled.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 8.0.0   | `extension` is nullable now. |

# Examples

<div class="example">

<div class="title">

`phpversion` example

</div>

```
<?php

// Prints e.g. 'Current PHP version: 8.3.12'
echo 'Current PHP version: ' . phpversion();

// Prints e.g. '1.22.3' or nothing if the extension isn't enabled
echo phpversion('zip');

?>

    
```

</div>

<div class="example">

<div class="title">

`PHP_VERSION_ID` example and usage

</div>

```
<?php

/**
 * PHP_VERSION_ID is defined as a number, where the higher the number
 * is, the newer a PHP version is used. It's defined as used in the above
 * expression:
 *
 * $version_id = $major_version * 10000 + $minor_version * 100 + $release_version;
 *
 * Now with PHP_VERSION_ID we can check for features this PHP version
 * may have, this doesn't require to use version_compare() every time
 * you check if the current PHP version may not support a feature.
 *
 * For example, we may here define the PHP_*_VERSION constants that's
 * not available in versions prior to 5.2.7
 */

if (PHP_VERSION_ID < 50207) {
    define('PHP_MAJOR_VERSION',   $version[0]);
    define('PHP_MINOR_VERSION',   $version[1]);
    define('PHP_RELEASE_VERSION', $version[2]);

    // and so on, ...
}

?>

    
```

</div>

# Notes

> [!NOTE]
> This information is also available in the predefined constant `PHP_VERSION`. More versioning information is available using the `PHP_*_VERSION` constants.

> [!NOTE]
> Some extensions may define their own version number. However, most bundled extension will use the PHP version as their version number.

# See Also

[PHP_VERSION constants](#reserved.constants.core), `version_compare`, `phpinfo`, `phpcredits`, `zend_version`
