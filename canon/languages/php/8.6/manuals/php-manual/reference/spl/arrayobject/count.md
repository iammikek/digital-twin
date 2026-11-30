<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::count

Get the number of public properties in the ArrayObject

# Description

    int ArrayObject::count()

Get the number of public properties in the `ArrayObject`.

# Parameters

# Return Values

The number of public properties in the `ArrayObject`.

> [!NOTE]
> When the `ArrayObject` is constructed from an array all properties are public.

# Examples

<div class="example">

<div class="title">

ArrayObject::count example

</div>

```
<?php
class Example {
    public $public = 'prop:public';
    private $prv   = 'prop:private';
    protected $prt = 'prop:protected';
}

$arrayobj = new ArrayObject(new Example());
var_dump($arrayobj->count());

$arrayobj = new ArrayObject(array('first','second','third'));
var_dump($arrayobj->count());
?>

    
```

    int(1)
    int(3)

        

</div>
