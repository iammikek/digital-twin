<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/createfrommutable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::createFromMutable

Returns new DateTimeImmutable instance encapsulating the given DateTime object

# Description

    static DateTimeImmutable::createFromMutable(DateTime $object)

# Parameters

`object`  
The mutable `DateTime` object that you want to convert to an immutable version. This object is not modified, but instead a new `DateTimeImmutable` instance is created containing the same date time and timezone information.

# Return Values

Returns a new `DateTimeImmutable` instance.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The method returns an instance of the currently invoked class now. Previously, it created a new instance of `DateTimeImmutable`. |

# Examples

<div class="example">

<div class="title">

Creating an immutable date time object

</div>

```
<?php
$date = new DateTime("2014-06-20 11:45 Europe/London");
$immutable = DateTimeImmutable::createFromMutable( $date );

    
```

</div>
