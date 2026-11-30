<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunction/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunction::\_\_construct

Constructs a ReflectionFunction object

# Description

<div data-wrapper="1" role="ReflectionFunction">

public

</div>

<div data-wrapper="1" role="ReflectionFunction">

ReflectionFunction::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionFunction">

Closure

</div>

<div data-wrapper="1" role="ReflectionFunction">

string

</div>

<div data-wrapper="1" role="ReflectionFunction">

function

</div>

Constructs a `ReflectionFunction` object.

# Parameters

`function`  
The name of the function to reflect or a [closure](#functions.anonymous).

# Errors/Exceptions

A `ReflectionException` if the `function` parameter does not contain a valid function.

# Examples

<div class="example">

<div class="title">

ReflectionFunction::\_\_construct example

</div>

```
<?php
/**
 * A simple counter
 *
 * @return    int
 */
function counter1()
{
    static $c = 0;
    return ++$c;
}

/**
 * Another simple counter
 *
 * @return    int
 */
$counter2 = function()
{
    static $d = 0;
    return ++$d;

};

function dumpReflectionFunction($func)
{
    // Print out basic information
    printf(
        "\n\n===> The %s function '%s'\n".
        "     declared in %s\n".
        "     lines %d to %d\n",
        $func->isInternal() ? 'internal' : 'user-defined',
        $func->getName(),
        $func->getFileName(),
        $func->getStartLine(),
        $func->getEndline()
    );

    // Print documentation comment
    printf("---> Documentation:\n %s\n", var_export($func->getDocComment(), true));

    // Print static variables if existent
    if ($statics = $func->getStaticVariables())
    {
        printf("---> Static variables: %s\n", var_export($statics, true));
    }
}

// Create an instance of the ReflectionFunction class
dumpReflectionFunction(new ReflectionFunction('counter1'));
dumpReflectionFunction(new ReflectionFunction($counter2));
?>

    
```

    ===> The user-defined function 'counter1'
         declared in Z:\reflectcounter.php
         lines 7 to 11
    ---> Documentation:
     '/**
     * A simple counter
     *
     * @return    int
     */'
    ---> Static variables: array (
      'c' => 0,
    )


    ===> The user-defined function '{closure}'
         declared in Z:\reflectcounter.php
         lines 18 to 23
    ---> Documentation:
     '/**
     * Another simple counter
     *
     * @return    int
     */'
    ---> Static variables: array (
      'd' => 0,
    )

        

</div>

# See Also

ReflectionMethod::\_\_construct, [Constructors](#language.oop5.decon.constructor)
