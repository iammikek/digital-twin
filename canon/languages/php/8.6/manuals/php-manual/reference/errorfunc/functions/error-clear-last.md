<!-- Source: PHP Documentation, php/doc-en, reference/errorfunc/functions/error-clear-last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

error_clear_last

Clear the most recent error

# Description

    void error_clear_last()

# Parameters

# Return Values

Clears the most recent errors, making it unable to be retrieved with `error_get_last`.

# Examples

<div class="example">

<div class="title">

An `error_clear_last` example

</div>

```
<?php
var_dump(error_get_last());
error_clear_last();
var_dump(error_get_last());

@$a = $b;

var_dump(error_get_last());
error_clear_last();
var_dump(error_get_last());
?>

    
```

    NULL
    NULL
    array(4) {
      ["type"]=>
      int(8)
      ["message"]=>
      string(21) "Undefined variable: b"
      ["file"]=>
      string(9) "%s"
      ["line"]=>
      int(6)
    }
    NULL

        

</div>

# See Also

[Error constants](#errorfunc.constants)
