<!-- Source: PHP Documentation, php/doc-en, reference/intl/functions/intl-get-error-code.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

intl_get_error_code

Get the last error code

# Description

    int intl_get_error_code()

Useful to handle errors occurred in static methods when there's no object to get error code from.

# Parameters

# Return Values

Error code returned by the last API function call.

# Examples

<div class="example">

<div class="title">

`intl_get_error_code` example

</div>

```
<?php
$coll = collator_create( '<bad_param>' );
if( !$coll ) {
    handle_error( intl_get_error_code() );
}
?>

    
```

</div>

# See Also

`intl_is_failure`, `intl_error_name`, `intl_get_error_message`, `collator_get_error_code`, `numfmt_get_error_code`
