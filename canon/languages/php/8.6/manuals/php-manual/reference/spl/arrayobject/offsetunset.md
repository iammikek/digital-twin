<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::offsetUnset

Unsets the value at the specified index

# Description

    void ArrayObject::offsetUnset(mixed $key)

Unsets the value at the specified index.

# Parameters

`key`  
The index being unset.

# Return Values

# Examples

<div class="example">

<div class="title">

ArrayObject::offsetUnset example

</div>

```
<?php
$arrayobj = new ArrayObject(array(0=>'zero',2=>'two'));
$arrayobj->offsetUnset(2);
var_dump($arrayobj);
?>

    
```

    object(ArrayObject)#1 (1) {
      ["storage":"ArrayObject":private]=>
      array(1) {
        [0]=>
        string(4) "zero"
      }
    }

        

</div>
