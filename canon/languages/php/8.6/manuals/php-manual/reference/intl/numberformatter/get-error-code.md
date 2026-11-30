<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/get-error-code.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::getErrorCode

numfmt_get_error_code

Get formatter's last error code

# Description

    int NumberFormatter::getErrorCode()

    int numfmt_get_error_code(NumberFormatter $formatter)

Get error code from the last function performed by the formatter.

# Parameters

`formatter`  
`NumberFormatter` object.

# Return Values

Returns error code from last formatter call.

# Examples

<div class="example">

<div class="title">

`numfmt_get_error_code` example

</div>

```
<?php
$fmt  = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
$data = numfmt_format($fmt, 1234567.891234567890000);
if (intl_is_failure(numfmt_get_error_code($fmt))) {
    echo 'Formatter error';
}
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new NumberFormatter( 'de_DE', NumberFormatter::DECIMAL );
$fmt->format(1234567.891234567890000);
if (intl_is_failure($fmt->getErrorCode())) {
    echo 'Formatter error';
}
?>

   
```

</div>

# See Also

`numfmt_get_error_message`, `intl_get_error_code`, `intl_is_failure`
