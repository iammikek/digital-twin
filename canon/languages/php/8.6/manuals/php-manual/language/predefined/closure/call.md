<!-- Source: PHP Documentation, php/doc-en, language/predefined/closure/call.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Closure::call

Binds and calls the closure

# Description

    mixed Closure::call(object $newThis, mixed $args)

Temporarily binds the closure to `newThis`, and calls it with any given parameters.

# Parameters

`newThis`  
The `object` to bind the closure to for the duration of the call.

`args`  
Zero or more parameters, which will be given as parameters to the closure.

# Return Values

Returns the return value of the closure.

# Examples

<div class="example">

<div class="title">

`Closure::call` example

</div>

```
<?php
class Value {
    protected $value;

    public function __construct($value) {
        $this->value = $value;
    }

    public function getValue() {
        return $this->value;
    }
}

$three = new Value(3);
$four = new Value(4);

$closure = function ($delta) { var_dump($this->getValue() + $delta); };
$closure->call($three, 4);
$closure->call($four, 4);
?>

   
```

    int(7)
    int(8)

       

</div>
