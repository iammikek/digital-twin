<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/get-error-message.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::getErrorMessage

collator_get_error_message

Get text for collator's last error code

# Description

    string Collator::getErrorMessage()

    string collator_get_error_message(Collator $object)

Retrieves the message for the last error.

# Parameters

`object`  
`Collator` object.

# Return Values

Description of an error occurred in the last Collator API function call, .

# Examples

<div class="example">

<div class="title">

`collator_get_error_message` example

</div>

```
<?php
$coll = collator_create( 'lt' );
if( collator_compare( $coll, 'y', 'k' ) === false ) {
    echo collator_get_error_message( $coll );
}
?>

    
```

</div>

# See Also

`collator_get_error_code`
