<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionreference/getid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionReference::getId

Get unique ID of a reference

# Description

    string ReflectionReference::getId()

Returns an ID which is unique for the reference for the lifetime of that reference. This ID can be used to compare references for equality, or to maintain a map of known references.

# Parameters

# Return Values

Returns a `string` of unspecified format.

# Examples

<div id="reflectionreference.getid.example.basic" class="example">

<div class="title">

Basic ReflectionReference::getId usage

</div>

```
<?php
$val1 = 'foo';
$val2 = 'bar';
$arr = [&$val1, &$val2, &$val1];

$rr1 = ReflectionReference::fromArrayElement($arr, 0);
$rr2 = ReflectionReference::fromArrayElement($arr, 1);
$rr3 = ReflectionReference::fromArrayElement($arr, 2);

var_dump($rr1->getId() === $rr2->getId());
var_dump($rr1->getId() === $rr3->getId());
?>

   
```

    bool(false)
    bool(true)

       

</div>
