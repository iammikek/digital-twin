<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/floatval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

floatval

Get float value of a variable

# Description

    float floatval(mixed $value)

Gets the `float` value of `value`.

# Parameters

`value`  
May be any scalar type. `floatval` should not be used on objects, as doing so will emit an `E_WARNING` level error and return 1.

# Return Values

The float value of the given variable. Empty arrays return 0, non-empty arrays return 1.

Strings will most likely return 0 although this depends on the leftmost characters of the string. The common rules of [float casting](#language.types.float.casting) apply.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The error level when converting from object was changed from `E_NOTICE` to `E_WARNING`. |

# Examples

<div class="example">

<div class="title">

`floatval` Example

</div>

```
<?php
$var = '122.34343The';
$float_value_of_var = floatval($var);
echo $float_value_of_var; // 122.34343
?>

    
```

</div>

<div class="example">

<div class="title">

`floatval` non-numeric leftmost characters Example

</div>

```
<?php
$var = 'The122.34343';
$float_value_of_var = floatval($var);
echo $float_value_of_var; // 0
?>

    
```

</div>

# See Also

`boolval`, `intval`, `strval`, `settype`, [Type juggling](#language.types.type-juggling)
