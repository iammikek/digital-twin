<!-- Source: PHP Documentation, php/doc-en, reference/intl/functions/intl-get-error-message.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

intl_get_error_message

Get description of the last error

# Description

    string intl_get_error_message()

Get error message from last internationalization function called.

# Parameters

# Return Values

Description of an error occurred in the last API function call.

# Examples

<div class="example">

<div class="title">

`intl_get_error_message` example

</div>

```
<?php

$bundle = resourcebundle_create('en_US', __DIR__ . '/does-not-exist', false);

if ($bundle === null) {
    $errorCode = intl_get_error_code();

    printf("Error name: %s\n", intl_error_name($errorCode));
    printf("Error message: %s\n", intl_get_error_message());
}

   
```

</div>

    Error name: U_MISSING_RESOURCE_ERROR
    Error message: resourcebundle_create(): Cannot load libICU resource bundle: U_MISSING_RESOURCE_ERROR

      

# See Also

`intl_error_name`, `intl_get_error_code`, `intl_is_failure`, `collator_get_error_message`, `numfmt_get_error_message`
