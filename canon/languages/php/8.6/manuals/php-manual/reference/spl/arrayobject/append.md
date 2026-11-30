<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::append

Appends the value

# Description

    void ArrayObject::append(mixed $value)

Appends a new value as the last element.

> [!NOTE]
> This method cannot be called when the `ArrayObject` was constructed from an object. Use ArrayObject::offsetSet instead.

# Parameters

`value`  
The value being appended.

# Return Values

# Examples

<div class="example">

<div class="title">

ArrayObject::append example

</div>

```
<?php
$arrayobj = new ArrayObject(array('first','second','third'));
$arrayobj->append('fourth');
$arrayobj->append(array('five', 'six'));
var_dump($arrayobj);
?>

    
```

    object(ArrayObject)#1 (1) {
      ["storage":"ArrayObject":private]=>
      array(5) {
        [0]=>
        string(5) "first"
        [1]=>
        string(6) "second"
        [2]=>
        string(5) "third"
        [3]=>
        string(6) "fourth"
        [4]=>
        array(2) {
          [0]=>
          string(4) "five"
          [1]=>
          string(3) "six"
        }
      }
    }

        

</div>

# See Also

ArrayObject::offsetSet
