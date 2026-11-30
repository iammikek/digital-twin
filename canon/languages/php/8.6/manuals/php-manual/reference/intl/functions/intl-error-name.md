<!-- Source: PHP Documentation, php/doc-en, reference/intl/functions/intl-error-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

intl_error_name

Get symbolic name for a given error code

# Description

    string intl_error_name(int $errorCode)

Return ICU error code name.

# Parameters

`errorCode`  
ICU error code.

# Return Values

The returned string will be the same as the name of the error code constant.

# Examples

<div class="example">

<div class="title">

`intl_error_name` example

</div>

```
<?php
$coll     = collator_create( 'en_RU' );
$err_code = collator_get_error_code( $coll );

printf( "Symbolic name for %d is %s\n.", $err_code, intl_error_name( $err_code ) );
?>

    
```

    Symbolic name for -128 is U_USING_FALLBACK_WARNING.

        

</div>

# See Also

`intl_is_failure`, `intl_get_error_code`, `intl_get_error_message`
