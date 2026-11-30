<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/unset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

unset

unset

a given variable

# Description

    void unset(mixed $var, mixed $vars)

`unset` destroys the specified variables.

The behavior of `unset` inside of a function can vary depending on what type of variable you are attempting to destroy.

If a globalized variable is `unset` inside of a function, only the local variable is destroyed. The variable in the calling environment will retain the same value as before `unset` was called.

<div class="example">

<div class="title">

Using `unset`

</div>

```
<?php
function destroy_foo() 
{
    global $foo;
    unset($foo);
}

$foo = 'bar';
destroy_foo();
echo $foo;
?>

    
```

</div>

To `unset` a global variable inside of a function, then use the `$GLOBALS` array to do so:

<div class="example">

<div class="title">

`unset` a Global Variable

</div>

```
<?php
function foo() 
{
    unset($GLOBALS['bar']);
}

$bar = "something";
foo();
?>

    
```

</div>

If a variable that is PASSED BY REFERENCE is `unset` inside of a function, only the local variable is destroyed. The variable in the calling environment will retain the same value as before `unset` was called.

<div class="example">

<div class="title">

`unset` with Reference

</div>

```
<?php
function foo(&$bar) 
{
    unset($bar);
    $bar = "blah";
}

$bar = 'something';
echo "$bar\n";

foo($bar);
echo "$bar\n";
?>

    
```

</div>

If a static variable is `unset` inside of a function, `unset` destroys the variable only in the context of the rest of a function. Following calls will restore the previous value of a variable.

<div class="example">

<div class="title">

`unset` with Static Variable

</div>

```
<?php
function foo()
{
    static $bar;
    $bar++;
    echo "Before unset: $bar, ";
    unset($bar);
    $bar = 23;
    echo "after unset: $bar\n";
}

foo();
foo();
foo();
?>

    
```

</div>

# Parameters

`var`  
The variable to be unset.

`vars`  
Further variables.

# Return Values

# Examples

<div class="example">

<div class="title">

`unset` example

</div>

```
<?php
// destroy a single variable
unset($foo);

// destroy a single element of an array
unset($bar['quux']);

// destroy more than one variable
unset($foo1, $foo2, $foo3);
?>

    
```

</div>

# Notes

> [!NOTE]
> It is possible to unset object properties visible in the current context.
>
> If declared, [\_\_get()](#object.get) is called when accessing an unset property, and [\_\_set()](#object.set) is called when setting an unset property.

> [!NOTE]
> It is not possible to unset `$this` inside an object method.

> [!NOTE]
> When using `unset` on inaccessible object properties, the [\_\_unset()](#object.unset) overloading method will be called, if declared.

> [!NOTE]
> Using `unset` on a property that has hooks throws an Error. See [property hooks](#language.oop5.property-hooks.isset-unset) for details.

# See Also

`isset`, `empty`, [\_\_unset()](#object.unset), `array_splice`, [(unset) casting](#language.types.null.casting)
