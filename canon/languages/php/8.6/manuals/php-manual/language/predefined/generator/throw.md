<!-- Source: PHP Documentation, php/doc-en, language/predefined/generator/throw.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Generator::throw

Throw an exception into the generator

# Description

    mixed Generator::throw(Throwable $exception)

Throws an exception into the generator and resumes execution of the generator. The behavior will be the same as if the current [`yield`](#control-structures.yield) expression was replaced with a `throw $exception` statement.

If the generator is already closed when this method is invoked, the exception will be thrown in the caller's context instead.

# Parameters

`exception`  
Exception to throw into the generator.

# Return Values

Returns the yielded value.

# Examples

<div class="example">

<div class="title">

Throwing an exception into a generator

</div>

```
<?php
function gen() {
    echo "Foo\n";
    try {
        yield;
    } catch (Exception $e) {
        echo "Exception: {$e->getMessage()}\n";
    }
    echo "Bar\n";
}
 
$gen = gen();
$gen->rewind();
$gen->throw(new Exception('Test'));
?>

    
```

    Foo
    Exception: Test
    Bar

        

</div>
