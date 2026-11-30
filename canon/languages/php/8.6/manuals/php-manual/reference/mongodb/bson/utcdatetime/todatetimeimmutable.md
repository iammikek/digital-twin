<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/utcdatetime/todatetimeimmutable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\UTCDateTime::toDateTimeImmutable

Returns the DateTimeImmutable representation of this UTCDateTime

# Description

    DateTimeImmutable MongoDB\BSON\UTCDateTime::toDateTimeImmutable()

# Parameters

# Return Values

Returns the `DateTimeImmutable` representation of this UTCDateTime. The returned `DateTimeImmutable` will use the UTC time zone.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\UTCDatetime::toDateTimeImmutable` example

</div>

```
<?php

$utcdatetime = new MongoDB\BSON\UTCDateTime(1416445411987);
$datetime = $utcdatetime->toDateTimeImmutable();
var_dump($datetime->format('r'));
var_dump($datetime->format('U.u'));
var_dump($datetime->getTimezone());

?>

   
```

    string(31) "Thu, 20 Nov 2014 01:03:31 +0000"
    string(17) "1416445411.987000"
    object(DateTimeZone)#3 (2) {
      ["timezone_type"]=>
      int(1)
      ["timezone"]=>
      string(6) "+00:00"
    }

       

</div>

# See Also

MongoDB\BSON\UTCDateTime::toDateTime

BSON Types: Date
