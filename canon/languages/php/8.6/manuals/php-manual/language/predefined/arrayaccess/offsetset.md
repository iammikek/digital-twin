<!-- Source: PHP Documentation, php/doc-en, language/predefined/arrayaccess/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayAccess::offsetSet

Assign a value to the specified offset

# Description

    void ArrayAccess::offsetSet(mixed $offset, mixed $value)

Assigns a value to the specified offset.

# Parameters

`offset`  
The offset to assign the value to.

`value`  
The value to set.

# Return Values

# Notes

> [!NOTE]
> The `offset` parameter will be set to `null` if another value is not available, like in the following example.
>
> <div class="informalexample">
>
> ```
> <?php
> $arrayaccess[] = "first value";
> $arrayaccess[] = "second value";
> print_r($arrayaccess);
> ?>
>
>      
> ```
>
>     Array
>     (
>         [0] => first value
>         [1] => second value
>     )
>
>          
>
> </div>

> [!NOTE]
> This function is not called in assignments by reference and otherwise indirect changes to array dimensions overloaded with `ArrayAccess` (indirect in the sense they are made not by changing the dimension directly, but by changing a sub-dimension or sub-property or assigning the array dimension by reference to another variable). Instead, `ArrayAccess::offsetGet` is called. The operation will only be successful if that method returns by reference.
