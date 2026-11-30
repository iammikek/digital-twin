<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/ini-set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ini_set

Sets the value of a configuration option

# Description

    string ini_set(string $option, string $value)

Sets the value of the given configuration option. The configuration option will keep this new value during the script's execution, and will be restored at the script's ending.

# Parameters

`option`  
Not all the available options can be changed using `ini_set`. There is a list of all available options in the [appendix](#ini.list).

`value`  
The new value for the option.

# Return Values

Returns the old value on success, `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | `value` now accepts any scalar type (including `null`). Previously, only `string` values were accepted. |

# Examples

<div class="example">

<div class="title">

Setting an ini option

</div>

```
<?php
echo ini_get('display_errors');

if (!ini_get('display_errors')) {
    ini_set('display_errors', '1');
}

echo ini_get('display_errors');
?>

    
```

</div>

# See Also

`get_cfg_var`, `ini_get`, `ini_get_all`, `ini_restore`, [How to change configuration settings](#configuration.changes)
