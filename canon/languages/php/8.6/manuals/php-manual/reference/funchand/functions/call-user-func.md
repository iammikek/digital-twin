<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/call-user-func.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

call_user_func

Call the callback given by the first parameter

# Description

    mixed call_user_func(callable $callback, mixed $args)

Calls the `callback` given by the first parameter and passes the remaining parameters as arguments.

# Parameters

`callback`  
The `callable` to be called.

`args`  
Zero or more parameters to be passed to the callback.

> [!NOTE]
> Note that the parameters for `call_user_func` are not passed by reference.
>
> <div class="example">
>
> <div class="title">
>
> `call_user_func` example and references
>
> </div>
>
> ```
> <?php
> error_reporting(E_ALL);
> function increment(&$var)
> {
>     $var++;
> }
>
> $a = 0;
> call_user_func('increment', $a);
> echo $a."\n";
>
> // it is possible to use this instead
> call_user_func_array('increment', array(&$a));
> echo $a."\n";
>
> // it is also possible to use a variable function
> $increment = 'increment';
> $increment($a);
> echo $a."\n";
> ?>
>
>          
> ```
>
>     Warning: Parameter 1 to increment() expected to be a reference, value given in …
>     0
>     1
>     2
>
>              
>
> </div>

# Return Values

Returns the return value of the callback.

# Examples

<div class="example">

<div class="title">

`call_user_func` example

</div>

```
<?php
function barber($type)
{
    echo "You wanted a $type haircut, no problem\n";
}
call_user_func('barber', "mushroom");
call_user_func('barber', "shave");
?>

    
```

    You wanted a mushroom haircut, no problem
    You wanted a shave haircut, no problem

        

</div>

<div class="example">

<div class="title">

`call_user_func` using namespace name

</div>

```
<?php

namespace Foobar;

class Foo {
    static public function test() {
        print "Hello world!\n";
    }
}

call_user_func(__NAMESPACE__ .'\Foo::test');
call_user_func(array(__NAMESPACE__ .'\Foo', 'test'));

?>

    
```

    Hello world!
    Hello world!

        

</div>

<div class="example">

<div class="title">

Using a class method with `call_user_func`

</div>

```
<?php

class myclass {
    static function say_hello()
    {
        echo "Hello!\n";
    }
}

$classname = "myclass";

call_user_func(array($classname, 'say_hello'));
call_user_func($classname .'::say_hello');

$myobject = new myclass();

call_user_func(array($myobject, 'say_hello'));

?>

    
```

    Hello!
    Hello!
    Hello!

        

</div>

<div class="example">

<div class="title">

Using lambda function with `call_user_func`

</div>

```
<?php
call_user_func(function($arg) { print "[$arg]\n"; }, 'test');
?>

    
```

    [test]

        

</div>

# Notes

# See Also

`call_user_func_array`, `is_callable`, [Variable functions](#functions.variable-functions), ReflectionFunction::invoke, ReflectionMethod::invoke
