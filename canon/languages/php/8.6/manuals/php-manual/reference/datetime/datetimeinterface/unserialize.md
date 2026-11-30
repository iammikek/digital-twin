<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeinterface/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::\_\_unserialize

DateTimeImmutable::\_\_unserialize

DateTimeInterface::\_\_unserialize

Unserialize an Datetime

# Description

    void DateTime::__unserialize(array $data)

    void DateTimeImmutable::__unserialize(array $data)

    void DateTimeInterface::__unserialize(array $data)

The [\_\_unserialize()](#object.unserialize) handler.

# Parameters

`data`  
The serialized `DateTime`.

# Return Values

# Examples

<div class="example">

<div class="title">

DateTime::\_\_unserialize example

</div>

```
<?php

class CustomDateTimeImmutable extends DateTimeImmutable
{
    #[\Override]
    public function __unserialize(array $data): void
    {
        echo "Time to `{$data['to']}`:\n\n";

        parent::__construct($data['date'], new DateTimeZone($data['timezone']));
    }
}

$serializedData = 'O:23:"CustomDateTimeImmutable":4:{s:4:"date";s:25:"2025-03-27T00:00:00+00:00";s:9:"timestamp";i:1743033600;s:8:"timezone";s:3:"UTC";s:2:"to";s:21:"Drink a cup of coffee";}';

var_dump(unserialize($serializedData));


   
```

    Time to `Drink a cup of coffee`:

    object(CustomDateTimeImmutable)#1 (3) {
      ["date"]=>
      string(26) "2025-03-27 00:00:00.000000"
      ["timezone_type"]=>
      int(1)
      ["timezone"]=>
      string(6) "+00:00"
    }

       

</div>

# Notes

> [!WARNING]
> An Error is thrown when attempting to unserialize a custom `DateTime` object if [\_\_serialize()](#object.serialize) is defined but [\_\_unserialize()](#object.unserialize) is missing.

# See Also

DateTime::\_\_serialize
