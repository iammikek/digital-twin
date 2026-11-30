<!-- Source: PHP Documentation, php/doc-en, language/predefined/generator/send.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Generator::send

Send a value to the generator

# Description

    mixed Generator::send(mixed $value)

Sends the given value to the generator as the result of the current [`yield`](#control-structures.yield) expression and resumes execution of the generator.

If the generator is not at a [`yield`](#control-structures.yield) expression when this method is called, it will first be let to advance to the first [`yield`](#control-structures.yield) expression before sending the value. As such it is not necessary to "prime" PHP generators with a Generator::next call (like it is done in Python).

# Parameters

`value`  
Value to send into the generator. This value will be the return value of the [`yield`](#control-structures.yield) expression the generator is currently at.

# Return Values

Returns the yielded value.

# Examples

<div class="example">

<div class="title">

Using Generator::send to inject values

</div>

```
<?php
function printer() {
    echo "I'm printer!".PHP_EOL;
    while (true) {
        $string = yield;
        echo $string.PHP_EOL;
    }
}

$printer = printer();
$printer->send('Hello world!');
$printer->send('Bye world!');
?>

    
```

    I'm printer!
    Hello world!
    Bye world!

        

</div>
