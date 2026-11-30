<!-- Source: PHP Documentation, php/doc-en, reference/errorfunc/functions/restore-error-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

restore_error_handler

Restores the previous error handler function

# Description

    true restore_error_handler()

Pops the error handler that was active before the most recent call to `set_error_handler` off the internal stack of error handlers and makes it active again, together with the `error_levels` mask it was registered with. The restored handler could be the built-in or a user defined function.

Calling this function more often than `set_error_handler` leaves the built-in error handler active; no error is raised.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`restore_error_handler` example

</div>

Decide if `unserialize` caused an error, then restore the original error handler.

```
<?php
function unserialize_handler($errno, $errstr)
{
    echo "Invalid serialized value.\n";
}

$serialized = 'foo';
set_error_handler('unserialize_handler');
$original = unserialize($serialized);
restore_error_handler();
?>

    
```

    Invalid serialized value.

        

</div>

# See Also

error_reporting

set_error_handler

get_error_handler

restore_exception_handler

trigger_error
