<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/strval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strval

Get string value of a variable

# Description

    string strval(mixed $value)

Get the string value of a variable. See the documentation on `string` for more information on converting to string.

This function performs no formatting on the returned value. If you are looking for a way to format a numeric value as a string, please see `sprintf` or `number_format`.

# Parameters

`value`  
The variable that is being converted to a `string`.

`value` may be any scalar type, `null`, or an `object` that implements the [\_\_toString()](#object.tostring) method. You cannot use `strval` on arrays or on objects that do not implement the [\_\_toString()](#object.tostring) method.

# Return Values

The `string` value of `value`.

# Examples

<div class="example">

<div class="title">

`strval` example using PHP magic [\_\_toString()](#object.tostring) method.

</div>

```
<?php
class StrValTest
{
    public function __toString()
    {
        return __CLASS__;
    }
}

// Prints 'StrValTest'
echo strval(new StrValTest);
?>

    
```

</div>

# See Also

`boolval`, `floatval`, `intval`, `settype`, `sprintf`, `number_format`, [Type juggling](#language.types.type-juggling), [\_\_toString()](#object.tostring)
