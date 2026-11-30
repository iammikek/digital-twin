<!-- Source: PHP Documentation, php/doc-en, reference/intl/functions/intl-is-failure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

intl_is_failure

Check whether the given error code indicates failure

# Description

    bool intl_is_failure(int $errorCode)

# Parameters

`errorCode`  
is a value that returned by functions: `intl_get_error_code`, `collator_get_error_code` .

# Return Values

`true` if it the code indicates some failure, and `false` in case of success or a warning.

# Examples

<div class="example">

<div class="title">

`intl_is_failure` example

</div>

```
<?php
function check( $err_code )
{
    var_export( intl_is_failure( $err_code ) );
    echo "\n";
}

check( U_ZERO_ERROR );
check( U_USING_FALLBACK_WARNING );
check( U_ILLEGAL_ARGUMENT_ERROR );
?>

    
```

    false
    false
    true

        

</div>

# See Also

`intl_get_error_code`, `collator_get_error_code`, `Collator-getErrorCode`
