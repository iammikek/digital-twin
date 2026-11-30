<!-- Source: PHP Documentation, php/doc-en, language/predefined/countable/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Countable::count

Count elements of an object

# Description

    int Countable::count()

This method is executed when the `value` for `count` is an object implementing `Countable`.

# Parameters

# Return Values

The custom count as an `int`.

# Examples

<div class="example">

<div class="title">

`Countable::count` example

</div>

```
<?php

class Counter implements Countable
{
    private $count = 0;

    public function count(): int
    {
        return ++$this->count;
    }
}

$counter = new Counter;

for ($i = 0; $i < 10; ++$i) {
    echo "I have been count()ed " . count($counter) . " times\n";
}

?>

   
```

    I have been count()ed 1 times
    I have been count()ed 2 times
    I have been count()ed 3 times
    I have been count()ed 4 times
    I have been count()ed 5 times
    I have been count()ed 6 times
    I have been count()ed 7 times
    I have been count()ed 8 times
    I have been count()ed 9 times
    I have been count()ed 10 times

       

</div>
