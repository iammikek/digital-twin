<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/get-error-code.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::getErrorCode

collator_get_error_code

Get collator's last error code

# Description

    int Collator::getErrorCode()

    int collator_get_error_code(Collator $object)

# Parameters

`object`  
`Collator` object.

# Return Values

Error code returned by the last Collator API function call, .

# Examples

<div class="example">

<div class="title">

`collator_get_error_code` example

</div>

```
<?php
$coll = collator_create( 'en_US' );
if( collator_get_attribute( $coll, Collator::FRENCH_COLLATION ) === false )
        handle_error( collator_get_error_code() );
?>

    
```

</div>

# See Also

`collator_get_error_message`
