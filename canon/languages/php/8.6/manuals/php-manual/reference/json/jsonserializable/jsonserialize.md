<!-- Source: PHP Documentation, php/doc-en, reference/json/jsonserializable/jsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

JsonSerializable::jsonSerialize

Specify data which should be serialized to JSON

# Description

    mixed JsonSerializable::jsonSerialize()

Serializes the object to a value that can be serialized natively by `json_encode`.

# Parameters

# Return Values

Returns data which can be serialized by `json_encode`, which is a value of any type other than a `resource`.

# Examples

<div class="example">

<div class="title">

JsonSerializable::jsonSerialize example returning an `array`

</div>

```
<?php
class ArrayValue implements JsonSerializable {
    private $array;
    public function __construct(array $array) {
        $this->array = $array;
    }

    public function jsonSerialize(): mixed {
        return $this->array;
    }
}

$array = [1, 2, 3];
echo json_encode(new ArrayValue($array), JSON_PRETTY_PRINT);
?>

    
```

    [
        1,
        2,
        3
    ]

        

</div>

<div class="example">

<div class="title">

JsonSerializable::jsonSerialize example returning an associative `array`

</div>

```
<?php
class ArrayValue implements JsonSerializable {
    private $array;
    public function __construct(array $array) {
        $this->array = $array;
    }

    public function jsonSerialize() {
        return $this->array;
    }
}

$array = ['foo' => 'bar', 'quux' => 'baz'];
echo json_encode(new ArrayValue($array), JSON_PRETTY_PRINT);
?>

    
```

    {
        "foo": "bar",
        "quux": "baz"
    }

        

</div>

<div class="example">

<div class="title">

JsonSerializable::jsonSerialize example returning an `int`

</div>

```
<?php
class IntegerValue implements JsonSerializable {
    private $number;
    public function __construct($number) {
        $this->number = (int) $number;
    }

    public function jsonSerialize() {
        return $this->number;
    }
}

echo json_encode(new IntegerValue(1), JSON_PRETTY_PRINT);
?>

    
```

    1

        

</div>

<div class="example">

<div class="title">

JsonSerializable::jsonSerialize example returning a `string`

</div>

```
<?php
class StringValue implements JsonSerializable {
    private $string;
    public function __construct($string) {
        $this->string = (string) $string;
    }

    public function jsonSerialize() {
        return $this->string;
    }
}

echo json_encode(new StringValue('Hello!'), JSON_PRETTY_PRINT);
?>

    
```

    "Hello!"

        

</div>
