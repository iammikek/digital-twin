<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::\_\_construct

Constructs a ReflectionMethod

# Description

<div data-wrapper="1" role="ReflectionMethod">

public

</div>

<div data-wrapper="1" role="ReflectionMethod">

ReflectionMethod::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionMethod">

object

</div>

<div data-wrapper="1" role="ReflectionMethod">

string

</div>

<div data-wrapper="1" role="ReflectionMethod">

objectOrMethod

</div>

<div data-wrapper="1" role="ReflectionMethod">

string

</div>

<div data-wrapper="1" role="ReflectionMethod">

method

</div>

Alternative signature (not supported with named arguments):

<div data-wrapper="1" role="ReflectionMethod">

public

</div>

<div data-wrapper="1" role="ReflectionMethod">

ReflectionMethod::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionMethod">

string

</div>

<div data-wrapper="1" role="ReflectionMethod">

classMethod

</div>

> [!WARNING]
> The alternative signature is deprecated as of PHP 8.4.0, use ReflectionMethod::createFromMethodName instead.

Constructs a new `ReflectionMethod`.

# Parameters

`objectOrMethod`  
Classname or object (instance of the class) that contains the method.

`method`  
Name of the method.

`classMethod`  
Class name and method name delimited by `::`.

# Errors/Exceptions

A `ReflectionException` is thrown if the given method does not exist.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::\_\_construct example

</div>

```
<?php
class Counter
{
    private static $c = 0;

    /**
     * Increment counter
     *
     * @final
     * @static
     * @access  public
     * @return  int
     */
    final public static function increment()
    {
        return ++self::$c;
    }
}

// Create an instance of the ReflectionMethod class
$method = new ReflectionMethod('Counter', 'increment');

// Print out basic information
printf(
    "===> The %s%s%s%s%s%s%s method '%s' (which is %s)\n" .
    "     declared in %s\n" .
    "     lines %d to %d\n" .
    "     having the modifiers %d[%s]\n",
        $method->isInternal() ? 'internal' : 'user-defined',
        $method->isAbstract() ? ' abstract' : '',
        $method->isFinal() ? ' final' : '',
        $method->isPublic() ? ' public' : '',
        $method->isPrivate() ? ' private' : '',
        $method->isProtected() ? ' protected' : '',
        $method->isStatic() ? ' static' : '',
        $method->getName(),
        $method->isConstructor() ? 'the constructor' : 'a regular method',
        $method->getFileName(),
        $method->getStartLine(),
        $method->getEndline(),
        $method->getModifiers(),
        implode(' ', Reflection::getModifierNames($method->getModifiers()))
);

// Print documentation comment
printf("---> Documentation:\n %s\n", var_export($method->getDocComment(), true));

// Print static variables if existent
if ($statics= $method->getStaticVariables()) {
    printf("---> Static variables: %s\n", var_export($statics, true));
}

// Invoke the method
printf("---> Invocation results in: ");
var_dump($method->invoke(NULL));
?>

    
```

    ===> The user-defined final public static method 'increment' (which is a regular method)
         declared in /Users/philip/cvs/phpdoc/test.php
         lines 14 to 17
         having the modifiers 261[final public static]
    ---> Documentation:
     '/**
         * Increment counter
         *
         * @final
         * @static
         * @access  public
         * @return  int
         */'
    ---> Invocation results in: int(1)

        

</div>

# See Also

ReflectionMethod::export, [Constructors](#language.oop5.decon.constructor)
