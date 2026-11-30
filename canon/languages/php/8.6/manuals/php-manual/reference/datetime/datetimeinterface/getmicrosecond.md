<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeinterface/getmicrosecond.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeInterface::getMicrosecond

DateTimeImmutable::getMicrosecond

DateTime::getMicrosecond

Gets the microsecond part of the Unix timestamp

# Description

    int DateTimeInterface::getMicrosecond()

    int DateTimeImmutable::getMicrosecond()

    int DateTime::getMicrosecond()

Gets the microsecond part of the Unix timestamp.

# Parameters

# Return Values

Returns the microsecond part of the Unix timestamp representing the date.

# Examples

<div id="datetimeinterface.getmicrosecond.example.basic" class="example">

<div class="title">

DateTimeInterface::getMicrosecond example

</div>

```
<?php
$date = new DateTimeImmutable('2024-01-01 12:34:56.789123');
var_dump($date->format('u'));
var_dump($date->getMicrosecond());
?>

   
```

    string(6) "789123"
    int(789123)

       

</div>

# See Also

DateTimeInterface::getTimestamp

DateTimeInterface::format
