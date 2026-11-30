<!-- Source: PHP Documentation, php/doc-en, reference/pcre/functions/preg-last-error-msg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

preg_last_error_msg

Returns the error message of the last PCRE regex execution

# Description

    string preg_last_error_msg()

Returns the error message of the last PCRE regex execution.

# Parameters

# Return Values

Returns the error message on success, or `"No error"` if no error has occurred.

# Examples

<div class="example">

<div class="title">

`preg_last_error_msg` example

</div>

```
<?php

preg_match('/(?:\D+|<\d+>)*[!?]/', 'foobar foobar foobar');

if (preg_last_error() !== PREG_NO_ERROR) {
    echo preg_last_error_msg();
}

?>

    
```

    Backtrack limit exhausted

        

</div>

# See Also

`preg_last_error`
