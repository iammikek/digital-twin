<!-- Source: PHP Documentation, php/doc-en, appendices/migration70/incompatible/foreach.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

## Changes to [`foreach`](#control-structures.foreach)

Minor changes have been made to the behaviour of the [`foreach`](#control-structures.foreach) control structure, primarily around the handling of the internal array pointer and modification of the array being iterated over.

### [`foreach`](#control-structures.foreach) no longer changes the internal array pointer

Prior to PHP 7, the internal array pointer was modified while an array was being iterated over with [`foreach`](#control-structures.foreach). This is no longer the case, as shown in the following example:

<div class="informalexample">

```
<?php
$array = [0, 1, 2];
foreach ($array as &$val) {
    var_dump(current($array));
}
?>

   
```

    int(1)
    int(2)
    bool(false)

       

    int(0)
    int(0)
    int(0)

       

</div>

### [`foreach`](#control-structures.foreach) by-value operates on a copy of the array

When used in the default by-value mode, [`foreach`](#control-structures.foreach) will now operate on a copy of the array being iterated rather than the array itself. This means that changes to the array made during iteration will not affect the values that are iterated.

### [`foreach`](#control-structures.foreach) by-reference has improved iteration behaviour

When iterating by-reference, [`foreach`](#control-structures.foreach) will now do a better job of tracking changes to the array made during iteration. For example, appending to an array while iterating will now result in the appended values being iterated over as well:

<div class="informalexample">

```
<?php
$array = [0];
foreach ($array as &$val) {
    var_dump($val);
    $array[1] = 1;
}
?>

   
```

    int(0)

       

    int(0)
    int(1)

       

</div>

### Iteration of non-`Traversable` objects

Iterating over a non-`Traversable` object will now have the same behaviour as iterating over by-reference arrays. This results in the [improved behaviour when modifying an array during iteration](#migration70.incompatible.foreach.by-ref) also being applied when properties are added to or removed from the object.
