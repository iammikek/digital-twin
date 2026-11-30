<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/get-error-message.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getErrorMessage

datefmt_get_error_message

Get the error text from the last operation

# Description

    string IntlDateFormatter::getErrorMessage()

    string datefmt_get_error_message(IntlDateFormatter $formatter)

Get the error text from the last operation.

# Parameters

`formatter`  
The formatter resource.

# Return Values

Description of the last error.

# Examples

<div class="example">

<div class="title">

`datefmt_get_error_message` example

</div>

```
<?php

$fmt = datefmt_create(
    'en_US',
    IntlDateFormatter::FULL,
    IntlDateFormatter::FULL,
    'America/Los_Angeles',
    IntlDateFormatter::GREGORIAN
);
$str = datefmt_format($fmt, 0);

printf(
    "ERROR: %s (%d)\n",
    datefmt_get_error_message($fmt),
    datefmt_get_error_code($fmt)
);
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new IntlDateFormatter(
    'en_US',
    IntlDateFormatter::FULL,
    IntlDateFormatter::FULL,
    'America/Los_Angeles',
    IntlDateFormatter::GREGORIAN
);
$str = $fmt->format(0);

printf(
    "ERROR: %s (%d)\n",
    $fmt->getErrorMessage(),
    $fmt->getErrorCode()
);
?>

   
```

</div>

    ERROR: U_ZERO_ERROR (0)

      

# See Also

`datefmt_get_error_code`, `intl_get_error_code`, `intl_is_failure`
