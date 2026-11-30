<!-- Source: PHP Documentation, php/doc-en, language/predefined/iteratoraggregate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Interface to create an external Iterator.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Traversable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Examples

<div id="iteratoraggregate.example.basic" class="example" role="class">

<div class="title">

Basic usage

</div>

```
<?php

class myData implements IteratorAggregate
{
    public function getIterator(): Traversable
    {
        return new ArrayIterator([
            "key one" => "item one",
            "key two" => "item two",
            "key three" => "item three"
        ]);
    }
}

$obj = new myData();

foreach ($obj as $key => $value) {
    var_dump($key, $value);
    echo "\n";
}

    
```

    string(7) "key one"
    string(8) "item one"

    string(7) "key two"
    string(8) "item two"

    string(9) "key three"
    string(10) "item three"


        

</div>
