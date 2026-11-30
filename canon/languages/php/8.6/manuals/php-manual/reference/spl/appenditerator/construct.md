<!-- Source: PHP Documentation, php/doc-en, reference/spl/appenditerator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

AppendIterator::\_\_construct

Constructs an AppendIterator

# Description

<div data-wrapper="1" role="AppendIterator">

public

</div>

<div data-wrapper="1" role="AppendIterator">

AppendIterator::\_\_construct

</div>

Constructs an AppendIterator.

# Parameters

# Examples

<div id="appenditerator.examples.foreach" class="example">

<div class="title">

Iterating AppendIterator with foreach

</div>

```
<?php
$pizzas   = new ArrayIterator(array('Margarita', 'Siciliana', 'Hawaii'));
$toppings = new ArrayIterator(array('Cheese', 'Anchovies', 'Olives', 'Pineapple', 'Ham'));

$appendIterator = new AppendIterator;
$appendIterator->append($pizzas);
$appendIterator->append($toppings);

foreach ($appendIterator as $key => $item) {
    echo $key . ' => ' . $item . PHP_EOL;
}
?>

    
```

    0 => Margarita
    1 => Siciliana
    2 => Hawaii
    0 => Cheese
    1 => Anchovies
    2 => Olives
    3 => Pineapple
    4 => Ham

        

</div>

<div id="appenditerator.examples.api" class="example">

<div class="title">

Iterating AppendIterator with the AppendIterator API

</div>

```
<?php
$pizzas   = new ArrayIterator(array('Margarita', 'Siciliana', 'Hawaii'));
$toppings = new ArrayIterator(array('Cheese', 'Anchovies', 'Olives', 'Pineapple', 'Ham'));

$appendIterator = new AppendIterator;
$appendIterator->append($pizzas);
$appendIterator->append($toppings);

while ($appendIterator->valid()) {
    printf(
        '%s => %s => %s%s',
        $appendIterator->getIteratorIndex(),
        $appendIterator->key(),
        $appendIterator->current(),
        PHP_EOL
    );
    $appendIterator->next();
}
?>

    
```

    0 => 0 => Margarita
    0 => 1 => Siciliana
    0 => 2 => Hawaii
    1 => 0 => Cheese
    1 => 1 => Anchovies
    1 => 2 => Olives
    1 => 3 => Pineapple
    1 => 4 => Ham

        

</div>

# Notes

> [!CAUTION]
> When using `iterator_to_array` to copy the values of the AppendIterator into an array, you have to set the optional `use_key` argument to `false`. When `use_key` is not `false` any keys reoccurring in inner iterators will get overwritten in the returned array. There is no way to preserve the original keys.

# See Also

AppendIterator::append
