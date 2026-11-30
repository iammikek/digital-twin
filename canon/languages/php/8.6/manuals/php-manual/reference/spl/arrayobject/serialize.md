<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/serialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::serialize

Serialize an ArrayObject

# Description

    string ArrayObject::serialize()

Serializes an `ArrayObject`.

# Parameters

# Return Values

The serialized representation of the `ArrayObject`.

# Examples

<div class="example">

<div class="title">

ArrayObject::serialize example

</div>

```
<?php
$o = new ArrayObject();

$s1 = serialize($o);
$s2 = $o->serialize();

var_dump($s1);
var_dump($s2);
?>

    
```

    string(45) "C:11:"ArrayObject":21:{x:i:0;a:0:{};m:a:0:{}}"
    string(21) "x:i:0;a:0:{};m:a:0:{}"

        

</div>

# See Also

ArrayObject::unserialize, `serialize`, [Serializing Objects](#language.oop5.serialization)
