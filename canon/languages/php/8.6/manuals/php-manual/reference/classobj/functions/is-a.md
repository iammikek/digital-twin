<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/is-a.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_a

Checks whether the object is of a given type or subtype

# Description

    bool is_a(mixed $object_or_class, string $class, [bool $allow_string = false])

Determines if the given `object_or_class` is the `class` object type, or has `class` as one of its supertypes.

# Parameters

`object_or_class`  
A class name or an object instance.

`class`  
The class or interface name

`allow_string`  
If this parameter is set to `false`, a string class name as `object_or_class` is not allowed. This also prevents calling the autoloader if the class doesn't exist.

# Return Values

Returns `true` if `object_or_class` is the `class` object type, or has `class` as one of its supertypes, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`is_a` example

</div>

```
<?php
// define a class
class WidgetFactory
{
  var $oink = 'moo';
}

// create a new object
$WF = new WidgetFactory();

if (is_a($WF, 'WidgetFactory')) {
  echo "yes, \$WF is still a WidgetFactory\n";
}
?>

    
```

</div>

<div class="example">

<div class="title">

Using the *instanceof* operator

</div>

```
<?php
// define a class
class WidgetFactory
{
  var $oink = 'moo';
}

// create a new object
$WF = new WidgetFactory();

if ($WF instanceof WidgetFactory) {
    echo 'Yes, $WF is a WidgetFactory';
}
?>

    
```

</div>

# See Also

`get_class`, `get_parent_class`, `is_subclass_of`
