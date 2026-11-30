<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/createfrominterface.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::createFromInterface

Returns new DateTimeImmutable object encapsulating the given DateTimeInterface object

# Description

    DateTimeImmutable DateTimeImmutable::createFromInterface(DateTimeInterface $object)

# Parameters

`object`  
The `DateTimeInterface` object that needs to be converted to an immutable version. This object is not modified, but instead a new `DateTimeImmutable` object is created containing the same date, time, and timezone information.

# Return Values

Returns a new `DateTimeImmutable` instance.

# Examples

<div class="example">

<div class="title">

Creating an immutable date time object

</div>

```
<?php
$date = new DateTime("2014-06-20 11:45 Europe/London");
$immutable = DateTimeImmutable::createFromInterface($date);

$date = new DateTimeImmutable("2014-06-20 11:45 Europe/London");
$also_immutable = DateTimeImmutable::createFromInterface($date);

    
```

</div>
