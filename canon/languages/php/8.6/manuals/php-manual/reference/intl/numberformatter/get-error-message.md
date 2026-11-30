<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/get-error-message.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::getErrorMessage

numfmt_get_error_message

Get formatter's last error message

# Description

    string NumberFormatter::getErrorMessage()

    string numfmt_get_error_message(NumberFormatter $formatter)

Get error message from the last function performed by the formatter.

# Parameters

`formatter`  
`NumberFormatter` object.

# Return Values

Returns error message from last formatter call.

# Examples

<div class="example">

<div class="title">

`numfmt_get_error_message` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
$data = numfmt_format($fmt, 1234567.891234567890000);
var_dump(numfmt_get_error_message($fmt));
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
var_dump(numfmt_get_error_message($fmt));
?>

   
```

</div>

# See Also

`numfmt_get_error_code`, `intl_get_error_code`, `intl_is_failure`
