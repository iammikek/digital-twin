<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/get-error-code.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getErrorCode

datefmt_get_error_code

Get the error code from last operation

# Description

    int IntlDateFormatter::getErrorCode()

    int datefmt_get_error_code(IntlDateFormatter $formatter)

Returns the error code from the last formatting operation.

# Parameters

`formatter`  
The formatter resource.

# Return Values

The error code, one of UErrorCode values. Initial value is U_ZERO_ERROR.

# Examples

<div class="example">

<div class="title">

`datefmt_get_error_code` example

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

`datefmt_get_error_message`, `intl_get_error_code`, `intl_is_failure`
