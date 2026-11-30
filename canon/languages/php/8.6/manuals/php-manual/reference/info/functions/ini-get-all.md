<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/ini-get-all.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ini_get_all

Gets all configuration options

# Description

    array ini_get_all([string $extension = null], [bool $details = true])

Returns all the registered configuration options.

# Parameters

`extension`  
An optional extension name. If not `null` or the `string` `core`, the function returns only options specific for that extension.

`details`  
Retrieve details settings or only the current value for each setting. Default is `true` (retrieve details).

# Return Values

Returns an associative array with directive name as the array key. Returns `false` and raises an `E_WARNING` level error if the `extension` doesn't exist.

When `details` is `true` (default) the array will contain `global_value` (set in `php.ini`), `local_value` (perhaps set with `ini_set` or `.htaccess`), `builtin_default_value` (the built-in default value of the directive, or `null` if it has none, independent of values set in `php.ini`, on the command line, or at runtime), and `access` (the access level).

When `details` is `false` the value will be the current value of the option.

See the [manual section](#configuration.changes.modes) for information on what access levels mean.

> [!NOTE]
> It's possible for a directive to have multiple access levels, which is why `access` shows the appropriate bitmask values.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | The `builtin_default_value` element was added to the details array returned for each directive. |

# Examples

<div class="example">

<div class="title">

`ini_get_all` examples

</div>

```
<?php
print_r(ini_get_all("pcre"));
print_r(ini_get_all());
?>

    
```

    Array
    (
        [pcre.backtrack_limit] => Array
            (
                [global_value] => 100000
                [local_value] => 100000
                [builtin_default_value] => 100000
                [access] => 7
            )

        [pcre.recursion_limit] => Array
            (
                [global_value] => 100000
                [local_value] => 100000
                [builtin_default_value] => 100000
                [access] => 7
            )

    )
    Array
    (
        [allow_call_time_pass_reference] => Array
            (
                [global_value] => 0
                [local_value] => 0
                [builtin_default_value] => 0
                [access] => 6
            )

        [allow_url_fopen] => Array
            (
                [global_value] => 1
                [local_value] => 1
                [builtin_default_value] => 1
                [access] => 4
            )

        ...

    )

        

</div>

<div class="example">

<div class="title">

Disabling `details`

</div>

```
<?php
print_r(ini_get_all("pcre", false)); // Added in PHP 5.3.0
print_r(ini_get_all(null, false)); // Added in PHP 5.3.0
?>

    
```

    Array
    (
        [pcre.backtrack_limit] => 100000
        [pcre.recursion_limit] => 100000
    )
    Array
    (
        [allow_call_time_pass_reference] => 0
        [allow_url_fopen] => 1
        ...
    )

        

</div>

# Notes

> [!NOTE]
> `ini_get_all` ignores "array" ini options such as `pdo.dsn.*`.

# See Also

[???](#configuration.changes), `ini_get`, `ini_restore`, `ini_set`, `get_loaded_extensions`, `phpinfo`, ReflectionExtension::getINIEntries
