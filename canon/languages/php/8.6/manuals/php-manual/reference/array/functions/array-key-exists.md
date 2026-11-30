<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-key-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_key_exists

Checks if the given key or index exists in the array

# Description

    bool array_key_exists(string $key, array $array)

`array_key_exists` returns `true` if the given `key` is set in the array. `key` can be any value possible for an array index.

# Parameters

`key`  
Value to check.

`array`  
An array with keys to check.

# Return Values

> [!NOTE]
> `array_key_exists` will search for the keys in the first dimension only. Nested keys in multidimensional arrays will not be found.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Using `null` in the `key` parameter is deprecated, use an empty string instead. |
| 8.0.0 | The `key` parameter now accepts `bool`, `float`, `int`, `null`, `resource`, and `string` as arguments. |
| 8.0.0 | Passing an `object` to the `array` parameter is no longer supported. |
| 7.4.0 | Passing an `object` to the `array` parameter has been deprecated. Use `property_exists` instead. |

# Examples

<div class="example">

<div class="title">

`array_key_exists` example

</div>

```
<?php
$searchArray = ['first' => 1, 'second' => 4];
var_dump(array_key_exists('first', $searchArray));
?>

    
```

    bool(true)

        

</div>

<div class="example">

<div class="title">

`array_key_exists` vs `isset`

</div>

`isset` does not return `true` for array keys that correspond to a `null` value, while `array_key_exists` does.

```
<?php
$searchArray = ['first' => null, 'second' => 4];

var_dump(isset($searchArray['first']));
var_dump(array_key_exists('first', $searchArray));
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

`isset`, `array_keys`, `in_array`, `property_exists`
