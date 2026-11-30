<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-zval-inspect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_zval_inspect

Returns information about the passed in value with data types, reference counts, etc

# Description

    array runkit7_zval_inspect(string $value)

# Parameters

`value`  
The value to return the representation of

# Return Values

The array returned by this function contains the following elements: `address`, `refcount` (optional), `is_ref` (optional), `type`

# Examples

<div class="example">

<div class="title">

`runkit7_zval_inspect` example

</div>

```
<?php

$var = new DateTime();
var_dump(runkit7_zval_inspect($var));

$var = 1;
var_dump(runkit7_zval_inspect($var));
?>

   
```

    array(4) {
      ["address"]=>
      string(14) "0x7f45ab21b1e0"
      ["refcount"]=>
      int(2)
      ["is_ref"]=>
      bool(false)
      ["type"]=>
      int(8)
    }

    array(2) {
      ["address"]=>
      string(14) "0x7f45ab21b1e0"
      ["type"]=>
      int(4)
    }

       

</div>

# See Also

References Explained

References Explained (by Derick Rethans)
