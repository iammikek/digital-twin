<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SplObjectStorage class provides a map from objects to data or, by ignoring data, an object set. This dual purpose can be useful in many cases involving the need to uniquely identify objects.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SplObjectStorage

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

SeekableIterator

</div>

<div data-wrapper="1" role="class">

Serializable

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Examples

<div class="example" role="class">

<div class="title">

`SplObjectStorage` as a set

</div>

```
<?php
// As an object set
$s = new SplObjectStorage();

$o1 = new stdClass;
$o2 = new stdClass;
$o3 = new stdClass;

$s->offsetSet($o1);
$s->offsetSet($o2);

var_dump($s->offsetExists($o1));
var_dump($s->offsetExists($o2));
var_dump($s->offsetExists($o3));

$s->offsetUnset($o2);

var_dump($s->offsetExists($o1));
var_dump($s->offsetExists($o2));
var_dump($s->offsetExists($o3));
?>

    
```

    bool(true)
    bool(true)
    bool(false)
    bool(true)
    bool(false)
    bool(false)

         

</div>

<div class="example" role="class">

<div class="title">

`SplObjectStorage` as a map

</div>

```
<?php
// As a map from objects to data
$s = new SplObjectStorage();

$o1 = new stdClass;
$o2 = new stdClass;
$o3 = new stdClass;

$s[$o1] = "data for object 1";
$s[$o2] = array(1,2,3);

if (isset($s[$o2])) {
    var_dump($s[$o2]);
}
?>

    
```

    array(3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

         

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Implement SeekableIterator, previously only Iterator was implemented. |
