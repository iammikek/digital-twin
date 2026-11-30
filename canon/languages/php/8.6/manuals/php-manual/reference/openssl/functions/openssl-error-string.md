<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-error-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_error_string

Return openSSL error message

# Description

    string openssl_error_string()

`openssl_error_string` returns the last error from the openSSL library. Error messages are queued, so this function should be called multiple times to collect all of the information. The last error will be the most recent one.

# Parameters

# Return Values

Returns an error message string, or `false` if there are no more error messages to return.

# Examples

<div class="example">

<div class="title">

`openssl_error_string` example

</div>

```
<?php
// lets assume you just called an openssl function that failed
while ($msg = openssl_error_string())
    echo $msg . "<br />\n";
?>

    
```

</div>
