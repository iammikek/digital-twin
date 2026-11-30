<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/insert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::insert

Inserts values at a given index

# Description

    void Ds\Sequence::insert(int $index, mixed $values)

Inserts values into the sequence at a given index.

# Parameters

`index`  
The index at which to insert. `0 <= index <= count`

> [!NOTE]
> You can insert at the index equal to the number of values.

`values`  
The value or values to insert.

# Return Values

# Errors/Exceptions

OutOfRangeException if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::insert` example

</div>

```
<?php
$sequence = new \Ds\Vector();

$sequence->insert(0, "e");             // [e]
$sequence->insert(1, "f");             // [e, f]
$sequence->insert(2, "g");             // [e, f, g]
$sequence->insert(0, "a", "b");        // [a, b, e, f, g]
$sequence->insert(2, ...["c", "d"]);   // [a, b, c, d, e, f, g]

var_dump($sequence);
?>

   
```

    object(Ds\Vector)#1 (7) {
      [0]=>
      string(1) "a"
      [1]=>
      string(1) "b"
      [2]=>
      string(1) "c"
      [3]=>
      string(1) "d"
      [4]=>
      string(1) "e"
      [5]=>
      string(1) "f"
      [6]=>
      string(1) "g"
    }

       

</div>
