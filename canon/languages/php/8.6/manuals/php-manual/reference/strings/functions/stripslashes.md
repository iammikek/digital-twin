<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/stripslashes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stripslashes

Un-quotes a quoted string

# Description

    string stripslashes(string $string)

Un-quotes a quoted string.

`stripslashes` can be used if you aren't inserting this data into a place (such as a database) that requires escaping. For example, if you're simply outputting data straight from an HTML form.

# Parameters

`string`  
The input string.

# Return Values

Returns a string with backslashes stripped off. (`\'` becomes `'` and so on.) Double backslashes (`\\`) are made into a single backslash (`\`).

# Examples

<div class="example">

<div class="title">

A `stripslashes` example

</div>

```
<?php
$str = "Is your name O\'reilly?";

// Outputs: Is your name O'reilly?
echo stripslashes($str);
?>

    
```

</div>

> [!NOTE]
> `stripslashes` is not recursive. If you want to apply this function to a multi-dimensional array, you need to use a recursive function.

<div class="example">

<div class="title">

Using `stripslashes` on an array

</div>

```
<?php
function stripslashes_deep($value)
{
    $value = is_array($value) ?
                array_map('stripslashes_deep', $value) :
                stripslashes($value);

    return $value;
}

// Example
$array = array("f\\'oo", "b\\'ar", array("fo\\'o", "b\\'ar"));
$array = stripslashes_deep($array);

// Output
print_r($array);
?>

    
```

    Array
    (
        [0] => f'oo
        [1] => b'ar
        [2] => Array
            (
                [0] => fo'o
                [1] => b'ar
            )

    )

        

</div>

# See Also

`addslashes`, `get_magic_quotes_gpc`
