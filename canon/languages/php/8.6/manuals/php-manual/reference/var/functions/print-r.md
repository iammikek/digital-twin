<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/print-r.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

print_r

Prints human-readable information about a variable

# Description

    string print_r(mixed $value, [bool $return = false])

`print_r` displays information about a variable in a way that's readable by humans.

`print_r`, `var_dump` and `var_export` will also show protected and private properties of objects. Static class members will not be shown.

# Parameters

`value`  
The expression to be printed.

`return`  
If you would like to capture the output of `print_r`, use the `return` parameter. When this parameter is set to `true`, `print_r` will return the information rather than print it.

# Return Values

If given a `string`, `int` or `float`, the value itself will be printed. If given an `array`, values will be presented in a format that shows keys and elements. Similar notation is used for `object`s.

When the `return` parameter is `true`, this function will return a `string`. Otherwise, the return value is `true`.

# Changelog

| Version | Description                                            |
|---------|--------------------------------------------------------|
| 8.4.0   | Return type changed from `stringbool` to `stringtrue`. |

# Examples

<div class="example">

<div class="title">

`print_r` example

</div>

```
<pre>
<?php
$a = array ('a' => 'apple', 'b' => 'banana', 'c' => array ('x', 'y', 'z'));
print_r($a);
?>
</pre>

    
```

    <pre>
    Array
    (
        [a] => apple
        [b] => banana
        [c] => Array
            (
                [0] => x
                [1] => y
                [2] => z
            )
    )
    </pre>

        

</div>

<div class="example">

<div class="title">

`return` parameter example

</div>

```
<?php
$b = array ('m' => 'monkey', 'foo' => 'bar', 'x' => array ('x', 'y', 'z'));
$results = print_r($b, true); // $results now contains output from print_r

print_r($results);
?>

    
```

</div>

# Notes

# See Also

`ob_start`, `var_dump`, `var_export`
