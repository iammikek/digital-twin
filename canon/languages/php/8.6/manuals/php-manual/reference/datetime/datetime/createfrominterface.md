<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/createfrominterface.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::createFromInterface

Returns new DateTime object encapsulating the given DateTimeInterface object

# Description

    DateTime DateTime::createFromInterface(DateTimeInterface $object)

# Parameters

`object`  
The `DateTimeInterface` object that needs to be converted to a mutable version. This object is not modified, but instead a new `DateTime` object is created containing the same date, time, and timezone information.

# Return Values

Returns a new `DateTime` instance.

# Examples

<div class="example">

<div class="title">

Creating a mutable date time object

</div>

```
<?php
$date = new DateTimeImmutable("2014-06-20 11:45 Europe/London");
$mutable = DateTime::createFromInterface($date);

$date = new DateTime("2014-06-20 11:45 Europe/London");
$also_mutable = DateTime::createFromInterface($date);

    
```

</div>
