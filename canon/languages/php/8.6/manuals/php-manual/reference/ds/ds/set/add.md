<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::add

Adds values to the set

# Description

    void Ds\Set::add(mixed $values)

Adds all given values to the set that haven't already been added.

> [!NOTE]
> Values of type `object` are supported. If an object implements `Ds\Hashable`, equality will be determined by the object's `equals` function. If an object does not implement `Ds\Hashable`, objects must be references to the same instance to be considered equal.

> [!CAUTION]
> All comparisons are strict (type and value).

# Parameters

`values`  
Values to add to the set.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Set::add` example using integers

</div>

```
<?php
$set = new \Ds\Set();

$set->add(1);
$set->add(1);
$set->add(2);
$set->add(3);

// Strict comparison would not treat these the same as int(1)
$set->add("1");
$set->add(true);

var_dump($set);
?>

   
```

    object(Ds\Set)#1 (5) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
      [3]=>
      string(1) "1"
      [4]=>
      bool(true)
    }

       

</div>

<div class="example">

<div class="title">

`Ds\Set::add` example using objects

</div>

```
<?php
class HashableObject implements \Ds\Hashable
{
    /**
     * An arbitrary value to use as the hash value. Does not define equality.
     */
    private $value;

    public function __construct($value)
    {
        $this->value = $value;
    }

    public function hash()
    {
        return $this->value;
    }

    public function equals($obj): bool
    {
        return $this->value === $obj->value;
    }
}

$set = new \Ds\Set();

$obj = new \ArrayIterator([]);

// Adding the same instance multiple times will only add the first.
$set->add($obj);
$set->add($obj);

// Adding multiple instances of the same object will add them all.
$set->add(new \stdClass());
$set->add(new \stdClass());

// Adding multiple instances of equal hashable objects will only add the first.
$set->add(new \HashableObject(1));
$set->add(new \HashableObject(1));
$set->add(new \HashableObject(2));
$set->add(new \HashableObject(2));

var_dump($set);
?>

   
```

    object(Ds\Set)#1 (5) {
      [0]=>
      object(ArrayIterator)#2 (1) {
        ["storage":"ArrayIterator":private]=>
        array(0) {
        }
      }
      [1]=>
      object(stdClass)#3 (0) {
      }
      [2]=>
      object(stdClass)#4 (0) {
      }
      [3]=>
      object(HashableObject)#5 (1) {
        ["value":"HashableObject":private]=>
        int(1)
      }
      [4]=>
      object(HashableObject)#6 (1) {
        ["value":"HashableObject":private]=>
        int(2)
      }
    }

       

</div>
