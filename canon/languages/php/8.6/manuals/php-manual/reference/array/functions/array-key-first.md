<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-key-first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_key_first

Gets the first key of an array

# Description

    int array_key_first(array $array)

Get the first key of the given `array` without affecting the internal array pointer.

# Parameters

`array`  
An array.

# Return Values

Returns the first key of `array` if the array is not empty; `null` otherwise.

# Examples

<div id="array_key_first.example.basic" class="example">

<div class="title">

Basic `array_key_first` Usage

</div>

```
<?php
$array = ['a' => 1, 'b' => 2, 'c' => 3];

$firstKey = array_key_first($array);

var_dump($firstKey);
?>

    
```

    string(1) "a"

        

</div>

# Notes

> [!TIP]
> There are several ways to provide this functionality for versions prior to PHP 7.3.0. It is possible to use `array_keys`, but that may be rather inefficient. It is also possible to use `reset` and `key`, but that may change the internal array pointer. An efficient solution, which does not change the internal array pointer, written as polyfill:
>
> <div class="informalexample">
>
> ```
> <?php
> if (!function_exists('array_key_first')) {
>     function array_key_first(array $arr) {
>         foreach($arr as $key => $unused) {
>             return $key;
>         }
>         return NULL;
>     }
> }
> ?>
>
>     
> ```
>
> </div>

# See Also

array_first

array_key_last

reset
