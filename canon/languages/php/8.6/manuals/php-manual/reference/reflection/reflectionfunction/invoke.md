<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunction/invoke.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunction::invoke

Invokes function

# Description

    mixed ReflectionFunction::invoke(mixed $args)

Invokes a reflected function.

# Parameters

`args`  
The passed in argument list. It accepts a variable number of arguments which are passed to the function much like `call_user_func` is.

# Return Values

Returns the result of the invoked function call.

# Examples

<div class="example">

<div class="title">

ReflectionFunction::invoke example

</div>

```
<?php
function title($title, $name)
{
    return sprintf("%s. %s\r\n", $title, $name);
}

$function = new ReflectionFunction('title');

echo $function->invoke('Dr', 'Phil');
?>

    
```

    Dr. Phil

        

</div>

# Notes

> [!NOTE]
> ReflectionFunction::invoke cannot be used when reference parameters are expected. ReflectionFunction::invokeArgs has to be used instead (passing references in the argument list).

# See Also

ReflectionFunction::export, [\_\_invoke()](#object.invoke), `call_user_func`
