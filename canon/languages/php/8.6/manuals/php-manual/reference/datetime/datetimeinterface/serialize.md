<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeinterface/serialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::\_\_serialize

DateTimeImmutable::\_\_serialize

DateTimeInterface::\_\_serialize

Serialize a DateTime

# Description

    array DateTime::__serialize()

    array DateTimeImmutable::__serialize()

    array DateTimeInterface::__serialize()

The [\_\_serialize()](#object.serialize) handler.

# Parameters

# Return Values

The serialized representation of the `DateTime` object.

# Examples

<div class="example">

<div class="title">

DateTime::\_\_serialize example

</div>

```
<?php

class CustomDateTimeImmutable extends DateTimeImmutable
{
    #[\Override]
    public function __serialize(): array
    {
        return [
            'date' => $this->format(DateTimeInterface::W3C),
            'timestamp' => $this->getTimestamp(),
            'timezone' => $this->getTimeZone()->getName(),
            'to' => 'Drink a cup of coffee',
        ];
    }
}

$date = new CustomDateTimeImmutable('2025-03-27');
var_dump(serialize($date));

   
```

    string(171) "O:23:"CustomDateTimeImmutable":4:{s:4:"date";s:25:"2025-03-27T00:00:00+00:00";s:9:"timestamp";i:1743033600;s:8:"timezone";s:3:"UTC";s:2:"to";s:21:"Drink a cup of coffee";}"

       

</div>

# Notes

> [!WARNING]
> An Error is thrown when attempting to unserialize a custom `DateTime` object if [\_\_serialize()](#object.serialize) is defined but [\_\_unserialize()](#object.unserialize) is missing.

# See Also

DateTime::\_\_unserialize
