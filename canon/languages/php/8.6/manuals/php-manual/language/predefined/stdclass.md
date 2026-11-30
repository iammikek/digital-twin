<!-- Source: PHP Documentation, php/doc-en, language/predefined/stdclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A generic empty class with dynamic properties.

</div>

<div data-wrapper="1" role="class">

Objects of this class can be instantiated with the [new](#language.oop5.basic.new) operator or created by [typecasting to object](#language.types.object.casting). Several PHP functions also create instances of this class, e.g. `json_decode`, `mysqli_fetch_object` or PDOStatement::fetchObject.

</div>

<div data-wrapper="1" role="class">

Despite not implementing [\_\_get()](#object.get)/[\_\_set()](#object.set) magic methods, this class allows dynamic properties and does not require the `#[\AllowDynamicProperties]` attribute.

</div>

<div data-wrapper="1" role="class">

This is not a base class as PHP does not have a concept of a universal base class. However, it is possible to create a custom class that extends `stdClass` and as a result inherits the functionality of dynamic properties.

</div>

# Class synopsis

<div role="class" data-wrapper="1" role="attribute">

\#\[\AllowDynamicProperties\]

</div>

<div data-wrapper="1" role="class">

stdClass

</div>

<div data-wrapper="1" role="class">

This class has no methods or default properties.

</div>

# Examples

<div id="stdclass.basic-example" class="example" role="class">

<div class="title">

Created as a result of typecasting to object

</div>

```
<?php
$obj = (object) array('foo' => 'bar');
var_dump($obj);

    
```

    object(stdClass)#1 (1) {
      ["foo"]=>
      string(3) "bar"
    }

        

</div>

<div id="stdclass.json-example" class="example" role="class">

<div class="title">

Created as a result of `json_decode`

</div>

```
<?php
$json = '{"foo":"bar"}';
var_dump(json_decode($json));

    
```

    object(stdClass)#1 (1) {
      ["foo"]=>
      string(3) "bar"
    }

        

</div>

<div id="stdclass.properties-example" class="example" role="class">

<div class="title">

Declaring dynamic properties

</div>

```
<?php
$obj = new stdClass();
$obj->foo = 42;
$obj->{1} = 42;
var_dump($obj);

    
```

    object(stdClass)#1 (2) {
      ["foo"]=>
      int(42)
      ["1"]=>
      int(42)
    }

        

</div>
