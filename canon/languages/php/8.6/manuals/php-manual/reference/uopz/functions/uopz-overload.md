<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-overload.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_overload

Overload a VM opcode

# Description

    void uopz_overload(int $opcode, Callable $callable)

Overloads the specified `opcode` with the user defined function

# Parameters

`opcode`  
A valid opcode, see constants for details of supported codes

`callable`  

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_overload` example

</div>

```
<?php
uopz_overload(ZEND_EXIT, function(){});

exit();
echo "Hello World";
?>

   
```

    Hello World

       

</div>
