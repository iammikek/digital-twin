<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/gettrace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::getTrace

Gets the trace of the executing generator

# Description

    array ReflectionGenerator::getTrace([int $options = DEBUG_BACKTRACE_PROVIDE_OBJECT])

Get the trace of the currently executing generator.

# Parameters

`options`  
The value of `options` can be any of the following flags.

| Option | Description |
|----|----|
| `DEBUG_BACKTRACE_PROVIDE_OBJECT` | Default. |
| `DEBUG_BACKTRACE_IGNORE_ARGS` | Don't include the argument information for functions in the stack trace. |

Available options

# Return Values

Returns the trace of the currently executing generator.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::getTrace example

</div>

```
<?php
function foo() {
    yield 1;
}

function bar()
{
    yield from foo();
}

function baz()
{
    yield from bar();
}

$gen = baz();
$gen->valid(); // start the generator

var_dump((new ReflectionGenerator($gen))->getTrace());

    
```

    array(2) {
      [0]=>
      array(4) {
        ["file"]=>
        string(18) "example.php"
        ["line"]=>
        int(8)
        ["function"]=>
        string(3) "foo"
        ["args"]=>
        array(0) {
        }
      }
      [1]=>
      array(4) {
        ["file"]=>
        string(18) "example.php"
        ["line"]=>
        int(12)
        ["function"]=>
        string(3) "bar"
        ["args"]=>
        array(0) {
        }
      }
    }

        

</div>

# See Also

ReflectionGenerator::getFunction, ReflectionGenerator::getThis
