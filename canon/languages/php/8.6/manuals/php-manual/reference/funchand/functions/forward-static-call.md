<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/forward-static-call.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

forward_static_call

Call a callback while preserving the current called class

# Description

    mixed forward_static_call(callable $callback, mixed $args)

Calls a user defined function or method given by the `callback` parameter, with the following arguments. This function must be called within a method context, it can't be used outside a class. When calling a method callback, it makes a [forwarding call](#language.oop5.late-static-bindings), so `static::` inside the method resolves to the same called class as in the caller. This is useful for static method callbacks that should behave like `self::` or `parent::`.

# Parameters

`callback`  
The function or method to be called. This parameter may be an array, with the name of the class, and the method, or a string, with a function name.

`args`  
Zero or more parameters to be passed to the callback.

# Return Values

Returns the function result, or `false` on error.

# Examples

<div class="example">

<div class="title">

`forward_static_call` example

</div>

```
<?php

class A
{
    const NAME = 'A';
    public static function test() {
        $args = func_get_args();
        echo static::NAME, " ".implode(',', $args)." \n";
    }
}

class B extends A
{
    const NAME = 'B';

    public static function test() {
        echo self::NAME, "\n";
        forward_static_call(array('A', 'test'), 'more', 'args');
        forward_static_call( 'test', 'other', 'args');
    }
}

B::test('foo');

function test() {
        $args = func_get_args();
        echo "C ".implode(',', $args)." \n";
    }

?>

    
```

    B
    B more,args 
    C other,args

        

</div>

# See Also

`forward_static_call_array`, `call_user_func_array`, `call_user_func`, `is_callable`
