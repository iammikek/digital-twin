<!-- Source: PHP Documentation, php/doc-en, reference/intl/messageformatter/get-error-message.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MessageFormatter::getErrorMessage

msgfmt_get_error_message

Get the error text from the last operation

# Description

    string MessageFormatter::getErrorMessage()

    string msgfmt_get_error_message(MessageFormatter $formatter)

Get the error text from the last operation.

# Parameters

`formatter`  
The message formatter

# Return Values

Description of the last error.

# Examples

<div class="example">

<div class="title">

`msgfmt_get_error_message` example

</div>

```
<?php
$fmt = msgfmt_create("en_US", "{0, number} monkeys on {1, number} trees");
$str = msgfmt_format($fmt, array());
if(!$str) {
    echo "ERROR: ".msgfmt_get_error_message($fmt) . " (" . msgfmt_get_error_code($fmt) . ")\n";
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
$fmt = new MessageFormatter("en_US", "{0, number} monkeys on {1, number} trees");
$str = $fmt->format(array());
if(!$str) {
    echo "ERROR: ".$fmt->getErrorMessage() . " (" . $fmt->getErrorCode() . ")\n";
}
?>

   
```

</div>

    ERROR: msgfmt_format: not enough parameters: U_ILLEGAL_ARGUMENT_ERROR (1)

      

# See Also

`msgfmt_get_error_code`, `intl_get_error_code`, `intl_is_failure`
