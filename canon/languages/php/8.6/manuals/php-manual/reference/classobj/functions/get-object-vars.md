<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/get-object-vars.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_object_vars

Gets the properties of the given object

# Description

    array get_object_vars(object $object)

Gets the accessible non-static properties of the given `object` according to scope.

# Parameters

`object`  
An object instance.

# Return Values

Returns an associative array of defined object accessible non-static properties for the specified `object` in scope.

# Examples

<div class="example">

<div class="title">

Use of `get_object_vars`

</div>

```
<?php

class Foo
{
    private $a;
    public $b = 1;
    public $c;
    private $d;
    static $e;

    public function test()
    {
        var_dump(get_object_vars($this));
    }
}

$test = new Foo();
var_dump(get_object_vars($test));

$test->test();

    
```

    array(2) {
      ["b"]=>
      int(1)
      ["c"]=>
      NULL
    }
    array(4) {
      ["a"]=>
      NULL
      ["b"]=>
      int(1)
      ["c"]=>
      NULL
      ["d"]=>
      NULL
    }

        

</div>

> [!NOTE]
> Uninitialized typed properties are considered inaccessible, and thus will not be included in the array.

# See Also

`get_class_methods`, `get_class_vars`
